# Static deployment safety

Publish only the selected template, not the entire source repository. This reduces accidental exposure of development files. The following example uses a fresh temporary directory and the Service Desk template; substitute `fieldnotes` if desired.

```sh
stage=$(mktemp -d)
cp templates/service-desk/index.html "$stage/"
# Inspect the template directory and copy its adjacent stylesheet by name.
ls -la templates/service-desk
```

After copying the stylesheet, inspect the staged files (including hidden files):

```sh
find "$stage" -print
find "$stage" -type l -print
python -m http.server 8000 --bind 127.0.0.1 --directory "$stage"
```

Open http://127.0.0.1:8000/ and check the layout, keyboard navigation and contact links. Stop the server with Ctrl+C. Upload only the reviewed staging directory to your static host.

## Review before upload

- Exclude `.git`, `.env` files, private keys, database dumps, editor backups and customer records. Do not copy entire working directories blindly.
- Reject symbolic links in the staging directory; hosting platforms can handle them differently.
- Replace fictional contact information with approved public details. Never embed API credentials in HTML, CSS or JavaScript.
- Check images and documents for confidential content and metadata before adding them.
- After deployment, verify the public pages and intended assets. If a credential was exposed, revoke or rotate it; deleting the file alone is insufficient.

This manual checklist is not a secret scanner or a guarantee of safe deployment. It does not inspect file contents or hosting configuration. No third-party service is needed for the local preview.
