import 'package:flutter/material.dart';

class InfoWidget extends StatelessWidget {
  final String uiType;
  final String message;
  final Map<String, dynamic>? data;

  const InfoWidget({
    super.key,
    required this.uiType,
    required this.message,
    this.data,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.only(bottom: 12),
      elevation: 3,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
      ),
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Header row with icon and title
            Row(
              children: [
                Icon(_getIcon(), color: _getColor(), size: 28),
                const SizedBox(width: 10),
                Text(
                  _getTitle(),
                  style: TextStyle(
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                    color: _getColor(),
                  ),
                ),
              ],
            ),
            const Divider(height: 20),
            // Message
            Text(
              message,
              style: const TextStyle(fontSize: 14),
            ),
            const SizedBox(height: 12),
            // Data fields
            if (data != null) ..._buildDataFields(),
          ],
        ),
      ),
    );
  }

  // Build key-value rows from data
  List<Widget> _buildDataFields() {
    final List<Widget> fields = [];
    data!.forEach((key, value) {
      if (value is! List && value is! Map) {
        fields.add(
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                SizedBox(
                  width: 140,
                  child: Text(
                    _formatKey(key),
                    style: const TextStyle(
                      fontWeight: FontWeight.w600,
                      color: Colors.grey,
                      fontSize: 13,
                    ),
                  ),
                ),
                Expanded(
                  child: Text(
                    '$value',
                    style: const TextStyle(fontSize: 13),
                  ),
                ),
              ],
            ),
          ),
        );
      }
    });
    return fields;
  }

  // Format snake_case keys to Title Case
  String _formatKey(String key) {
    return key
        .split('_')
        .map((w) => w[0].toUpperCase() + w.substring(1))
        .join(' ');
  }

  IconData _getIcon() {
    switch (uiType) {
      case 'tracking_page':
        return Icons.local_shipping;
      case 'refund_page':
        return Icons.money_off;
      case 'complaint_page':
        return Icons.report_problem;
      case 'escalation_page':
        return Icons.support_agent;
      case 'flight_page':
        return Icons.flight;
      default:
        return Icons.info;
    }
  }

  Color _getColor() {
    switch (uiType) {
      case 'tracking_page':
        return Colors.blue;
      case 'refund_page':
        return Colors.green;
      case 'complaint_page':
        return Colors.orange;
      case 'escalation_page':
        return Colors.red;
      case 'flight_page':
        return Colors.purple;
      default:
        return Colors.grey;
    }
  }

  String _getTitle() {
    switch (uiType) {
      case 'tracking_page':
        return 'Order Tracking';
      case 'refund_page':
        return 'Refund Status';
      case 'complaint_page':
        return 'Complaint Logged';
      case 'escalation_page':
        return 'Escalation';
      case 'flight_page':
        return 'Available Flights';
      default:
        return 'Information';
    }
  }
}