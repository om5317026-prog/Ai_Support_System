import 'dart:convert';
import 'package:http/http.dart' as http;
import '../models/chat_response.dart';

class ApiService {
  // Use 10.0.2.2 for Android emulator, 127.0.0.1 for Windows desktop
  static const String baseUrl = 'http://127.0.0.1:8000';
  static const String sessionId = 'flutter_session_1';

  static Future<ChatResponse> sendMessage(String message) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/chat'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'message': message,
          'session_id': sessionId,
        }),
      );

      if (response.statusCode == 200) {
        final json = jsonDecode(response.body);
        return ChatResponse.fromJson(json);
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } catch (e) {
      // Return fallback response if server is unreachable
      return ChatResponse(
        intent: 'unknown',
        toolCalled: 'none',
        uiType: 'text_page',
        message: 'Could not connect to server. Is the backend running?',
        data: null,
      );
    }
  }
}