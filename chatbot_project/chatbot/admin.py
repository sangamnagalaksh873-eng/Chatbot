from django.contrib import admin
from .models import Conversation, ChatMessage

# Register your models here.

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "user",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "title",
        "user__username",
        "user__email",
    )

    list_filter = ("created_at",)


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "conversation",
        "role",
        "created_at",
    )

    list_filter = ("role", "created_at")
    search_fields = ("content",)