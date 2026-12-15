# dash-php-fig

dash-php-fig is a docset for [Dash](https://kapeli.com/dash) with the documents of the [PHP-FIG](https://www.php-fig.org/):

* the [PHP Standard Recommendations](https://www.php-fig.org/psr/) (PSRs) and their meta documents
* the [PHP Evolving Recommendations](https://www.php-fig.org/per/) (PERs)
* the [bylaws](https://www.php-fig.org/bylaws/) and the [FAQ](https://www.php-fig.org/faqs/)

![](screenshot.png)

## Installing

Open the preferences of Dash, switch to `Downloads`, click `+` and enter the feed URL
`https://raw.githubusercontent.com/pfefferle/dash-php-fig/master/PHP-FIG.xml`.

## Build

The build needs git and Python 3 with the packages from `requirements.txt` (`$ pip install -r requirements.txt`).

`$ ./build.py` downloads the documents to `cache`, generates `PHP-FIG.docset` and packs `PHP-FIG.tgz`. With `--cached` it uses the documents of the last download.

New PSRs, PERs and bylaws are added automatically, as soon as they are part of the [website](https://github.com/php-fig/www.php-fig.org).

## Release

Run the "Release docset" workflow on the `master` branch and enter the new version. It builds the docset from the latest documents, creates the GitHub release and updates `PHP-FIG.xml`, so that Dash offers the update. On any other branch, the workflow only builds the docset and attaches it to the run.

## Licenses

The documents are published under [CC BY 3.0](https://github.com/php-fig/fig-standards/blob/master/LICENSE-CC.md), the code under the [MIT License](https://github.com/php-fig/fig-standards/blob/master/LICENSE-MIT.md).
