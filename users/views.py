from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from .forms import UserForm
import requests
import xml.etree.ElementTree as ET
from .models import User


class add_user(View):
    template_name = 'users.html'
    form_class = UserForm

    def get(self, request):

        return render(request, self.template_name, {'form': self.form_class()})

    def post(self, request):
        form = self.form_class(request.POST)

        if form.is_valid():
            nickname = self._get_nickname(form.cleaned_data['group'])
            obj = form.save(commit=False)
            obj.nickname = nickname
            obj.save()
            return HttpResponse('Cadastro realizado com sucesso')
        return render(request, self.template_name, {'form': form})

    def _get_nickname(self, group):
        if group == 'v':
            response = requests.get(
                'https://raw.githubusercontent.com/uolhost/test-backend-Java/master/referencias/vingadores.json').json()
            nickname = [i['codinome'] for i in response['vingadores']]
        elif group == 'jv':
            response = requests.get(
                'https://raw.githubusercontent.com/uolhost/test-backend-Java/master/referencias/liga_da_justica.xml')
            root = ET.fromstring(response.content)
            nickname_element = root.find('codinomes')

            nickname = [
                codinome.text for codinome in nickname_element.findall('codinome')]
        busyUser = User.objects.values_list('nickname', flat=True)
        emptyUser = set(nickname) - set(busyUser)

        if not emptyUser:
            return

        return list(emptyUser)[0]
