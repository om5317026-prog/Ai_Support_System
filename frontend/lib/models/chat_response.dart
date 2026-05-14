class ChatResponse {
  final String intent;
  final String toolCalled;
  final String uiType;
  final String message;
  final Map<String, dynamic>? data;

  ChatResponse({
    required this.intent,
    required this.toolCalled,
    required this.uiType,
    required this.message,
    this.data,
  });

  factory ChatResponse.fromJson(Map<String, dynamic> json) {
    return ChatResponse(
      intent: json['intent'] ?? 'unknown',
      toolCalled: json['tool_called'] ?? 'none',
      uiType: json['ui_type'] ?? 'text_page',
      message: json['message'] ?? '',
      data: json['data'],
    );
  }
}