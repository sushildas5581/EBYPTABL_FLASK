from flask import Flask, render_template, request, jsonify
from typing import List

app = Flask(__name__)

class EBYPTABLAnalyzer:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.data = []
        self.parse_file()
    
    def parse_file(self):
        """Parse the EBYPTABL.TXT file and extract the 6 columns using fixed-width positions."""
        print(f"📂 Reading file: {self.file_path}")
        try:
            with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            print(f"📄 Total lines in file: {len(lines)}")
            total_rows = 0
            filtered_rows = 0
            
            # Skip header lines (first 4 lines)
            for line in lines[4:]:
                if line.strip():
                    # Parse fixed-width columns
                    try:
                        sub_pln = line[0:3].strip()
                        svc_pln = line[4:7].strip()
                        network_id = line[8:15].strip()
                        vip = line[16:20].strip()
                        seq = line[21:25].strip()
                        edit = line[26:31].strip()
                        
                        if sub_pln and seq and edit:  # Valid row
                            total_rows += 1
                            # Filter: Only include rows with SUB_PLN = 780 and SVC_PLN = 780
                            if sub_pln == '780' and svc_pln == '780':
                                self.data.append({
                                    'SUB_PLN': sub_pln,
                                    'SVC_PLN': svc_pln,
                                    'NETWORK_ID': network_id if network_id else '',
                                    'VIP': vip,
                                    'SEQ': seq,
                                    'EDIT': edit
                                })
                                filtered_rows += 1
                    except Exception as e:
                        continue  # Skip malformed lines
            
            print(f"✅ Parsing complete!")
            print(f"   Total rows parsed: {total_rows}")
            print(f"   Rows matching SUB_PLN=780 & SVC_PLN=780: {filtered_rows}")
            
        except Exception as e:
            print(f"❌ Error reading file: {str(e)}")
            raise Exception(f"Error reading file: {str(e)}")
    
    def find_edit_rows(self, edit_code: str, vip: str) -> List[dict]:
        """Find all rows matching the EDIT code and VIP."""
        return [row for row in self.data if row['EDIT'] == edit_code and row['VIP'] == vip]
    
    def get_unique_edits(self) -> List[str]:
        """Get list of unique EDIT codes in the data."""
        return sorted(list(set(row['EDIT'] for row in self.data)))
    
    def analyze_gaps(self, edit_code: str, free_slots: int, vip: str) -> dict:
        """Analyze gaps for the given EDIT code, FREE_SLOTS requirement, and VIP."""
        
        # Find all rows with matching EDIT and VIP
        matching_rows = self.find_edit_rows(edit_code, vip)
        
        # Case 2: EDIT not found
        if not matching_rows:
            return {
                'status': 'not_found',
                'edit_code': edit_code,
                'vip': vip,
                'free_slots': free_slots,
                'unique_edits': self.get_unique_edits()[:20]
            }
        
        # Sort by SEQ
        matching_rows.sort(key=lambda x: int(x['SEQ']))
        
        # Extract SEQ values
        seq_values = [int(row['SEQ']) for row in matching_rows]
        
        # Check for gaps between consecutive SEQ values
        for i in range(len(seq_values) - 1):
            current_seq = seq_values[i]
            next_seq = seq_values[i + 1]
            gap = next_seq - current_seq - 1
            
            if gap >= free_slots:
                # Case 1A: Gap found
                return {
                    'status': 'gap_found',
                    'edit_code': edit_code,
                    'vip': vip,
                    'free_slots': free_slots,
                    'gap': gap,
                    'row_before': matching_rows[i],
                    'row_after': matching_rows[i + 1],
                    'available_start': int(matching_rows[i]['SEQ']) + 1,
                    'available_end': int(matching_rows[i + 1]['SEQ']) - 1
                }
        
        # Case 1B: No sufficient gap found
        return {
            'status': 'no_gap',
            'edit_code': edit_code,
            'vip': vip,
            'free_slots': free_slots,
            'last_row': matching_rows[-1]
        }

# Initialize analyzer
try:
    analyzer = EBYPTABLAnalyzer('EBYPTABL.TXT')
    file_loaded = True
    total_rows = len(analyzer.data)
except Exception as e:
    analyzer = None
    file_loaded = False
    error_message = str(e)

@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html', 
                         file_loaded=file_loaded, 
                         total_rows=total_rows if file_loaded else 0)

@app.route('/analyze', methods=['POST'])
def analyze():
    """Handle analysis request."""
    if not file_loaded:
        return jsonify({'error': 'File not loaded. Please ensure EBYPTABL.TXT exists.'}), 500
    
    # Get form data
    edit_code = request.form.get('edit_code', '').strip().upper()
    vip = request.form.get('vip', '').strip()
    try:
        free_slots = int(request.form.get('free_slots', 1))
    except ValueError:
        return jsonify({'error': 'FREE_SLOTS must be a number'}), 400
    
    # Validate inputs
    if not edit_code:
        return jsonify({'error': 'Please enter an EDIT code'}), 400
    if not vip:
        return jsonify({'error': 'Please enter a VIP value'}), 400
    if free_slots < 1:
        return jsonify({'error': 'FREE_SLOTS must be at least 1'}), 400
    
    # Analyze
    result = analyzer.analyze_gaps(edit_code, free_slots, vip)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

# Made with Bob
