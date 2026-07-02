from django.utils.encoding import uri_to_iri

from ...utils import bench_setup


class UriToIri:
    def setup(self):
        bench_setup()
        self.valid_uri = "%C3%A9" * 100_000
        self.invalid_uri = "%FF%FE" * 100_000

    def time_uri_to_iri_valid(self):
        uri_to_iri(self.valid_uri)

    def time_uri_to_iri_invalid(self):
        uri_to_iri(self.invalid_uri)
