import pandas as pd
import numpy as np

def analyze_ops_data(csv_path):
    """
    Analyzes quick-commerce operations data (SLA breaches, order volume).
    """
    try:
        df = pd.read_csv(csv_path)
        print(f"Loaded {len(df)} rows from {csv_path}")
        
        # Sample analysis: SLA Breach Rate
        if 'delivery_status' in df.columns:
            sla_breach = df[df['delivery_status'] == 'breached']
            breach_rate = len(sla_breach) / len(df) * 100
            print(f"Overall SLA Breach Rate: {breach_rate:.2f}%")
        
        # Sample analysis: Orders by Hub
        if 'hub_name' in df.columns:
            hub_counts = df['hub_name'].value_counts()
            print("\nOrders by Hub:")
            print(hub_counts)
            
        return df
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    # Example usage with a placeholder
    print("Quick-Commerce Operations Analyzer")
    print("Usage: analyze_ops_data('data.csv')")
