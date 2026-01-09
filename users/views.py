from datetime import datetime
from rest_framework.exceptions import ValidationError
from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import User, NEW, CODE_VERIFIED
from .serializers import SignUpSerializer
from rest_framework import permissions


class SignUpView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = SignUpSerializer
    permission_classes = (permissions.AllowAny, )


class  VerifyCode(APIView):
    permissions_class = (permissions.IsAuthenticated, )

    def post(self, *args, **kwargs):
        user = self.request.user
        code = self.request.data.get('code')

        self.check_verify_code(user, code)

        data = {
            'success' : True,
            'auth_status': user.auth_status,
            'access_token': user.token()['access'],
            'refresh': user.token()['refresh_toen']
        }

        return Response(data)

    @staticmethod
    def check_verify_code(user, code):
        verify = user.codes.filter(code=code, confirmed=False, expirtion_time_gte=datetime.now())
        if not verify.exists():
            data = {
                "success": False,
                "message": "Bu telefon raqami allaqachon ma'lumotlar bazasida bor"
            }
            raise ValidationError(data)
        else:
            verify.confirmed = True

        if user.auth_status == NEW:
             user.auth_status == CODE_VERIFIED
             user.save()

        return True

