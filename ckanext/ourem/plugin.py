# encoding: utf-8
import ckan.plugins as plugins
import ckan.plugins.toolkit as toolkit


def ourem_featured_groups():
    """Retorna os grupos com mais datasets (para a homepage)."""
    try:
        groups = toolkit.get_action('group_list')(
            {}, {'sort': 'package_count desc', 'all_fields': True, 'limit': 8}
        )
        return groups[:8]
    except Exception:
        return []


def ourem_recent_datasets(limit=4):
    """Retorna os datasets mais recentes para a secção de destaque."""
    try:
        result = toolkit.get_action('package_search')(
            {}, {'sort': 'metadata_modified desc', 'rows': limit}
        )
        return result.get('results', [])
    except Exception:
        return []


def ourem_stats():
    """Retorna estatísticas gerais do portal."""
    try:
        packages = toolkit.get_action('package_search')({}, {'rows': 0})
        orgs = toolkit.get_action('organization_list')({}, {})
        resources = toolkit.get_action('resource_search')({}, {'query': 'name:'})
        return {
            'datasets': packages.get('count', 0),
            'organizations': len(orgs),
            'resources': resources.get('count', 0),
        }
    except Exception:
        return {'datasets': 0, 'organizations': 0, 'resources': 0}


class OuremThemePlugin(plugins.SingletonPlugin):
    """
    Extensão de tema para o portal de Dados Abertos do Município de Ourém.
    Compatível com CKAN 2.10+ (Bootstrap 5).
    """

    plugins.implements(plugins.IConfigurer)
    plugins.implements(plugins.ITemplateHelpers)

    # ── IConfigurer ──────────────────────────────────────────────
    def update_config(self, config):
        toolkit.add_template_directory(config, 'templates')
        toolkit.add_public_directory(config, 'public')
        toolkit.add_resource('public', 'ckanext-ourem')

    # ── ITemplateHelpers ─────────────────────────────────────────
    def get_helpers(self):
        return {
            'ourem_featured_groups': ourem_featured_groups,
            'ourem_recent_datasets': ourem_recent_datasets,
            'ourem_stats': ourem_stats,
        }
