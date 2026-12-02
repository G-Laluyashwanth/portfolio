"""Unfold admin branding, sidebar navigation, and dashboard callbacks."""


def environment_callback(request):
    from django.conf import settings

    if settings.DEBUG:
        return ['Development', 'info']
    return ['Production', 'success']


def dashboard_callback(request, context):
    from apps.core.models import Post
    from apps.projects.models import Project

    context.update({
        'portfolio_stats': {
            'projects': Project.objects.filter(is_published=True).count(),
            'posts': Post.objects.filter(is_published=True).count(),
            'drafts': Project.objects.filter(is_published=False).count(),
        },
    })
    return context


def _nav_item(title, icon, link):
    return {'title': title, 'icon': icon, 'link': link}


UNFOLD_SIDEBAR = [
    {
        'title': 'Overview',
        'separator': True,
        'items': [
            _nav_item('Dashboard', 'dashboard', '/admin/'),
            _nav_item('View site', 'public', '/'),
        ],
    },
    {
        'title': 'Site',
        'collapsible': True,
        'items': [
            _nav_item('Site settings', 'settings', '/admin/core/sitesettings/1/change/'),
            _nav_item('Hero section', 'home', '/admin/core/herosection/'),
        ],
    },
    {
        'title': 'Portfolio',
        'collapsible': True,
        'items': [
            _nav_item('Projects', 'work', '/admin/projects/project/'),
            _nav_item('Tech stack', 'code', '/admin/projects/techstack/'),
            _nav_item('Writing', 'edit_note', '/admin/core/post/'),
        ],
    },
    {
        'title': 'Profile',
        'collapsible': True,
        'items': [
            _nav_item('Experience', 'business_center', '/admin/experience/experience/'),
            _nav_item('Education', 'school', '/admin/experience/education/'),
            _nav_item('Skill categories', 'category', '/admin/skills/skillcategory/'),
            _nav_item('Skills', 'psychology', '/admin/skills/skill/'),
        ],
    },
]
