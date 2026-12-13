# Pairing a Hisense VIDAA TV

Many VIDAA TVs accept MQTT on port 36669 only with TLS and a client certificate (the one the RemoteNOW app uses),
and then ask for a PIN shown on the TV. **tinyTV does not ship that certificate.** Get it yourself, from a source
you trust, and keep it out of git.

1. Check the TV:

   ```bash
   node scripts/tinytv-setup.mjs discover
   ```

   "TLS needs a client certificate" means you need the steps below.
2. Use a client certificate and key you are authorized to use on your TV. Keep them private.
3. Put the files in `$TINYTV_DIR/certs/` (default `~/.tinytv/certs/`): `rcm_certchain_pem.cer`, `rcm_pem_privkey.pkcs8`.
4. Pair: `pip install paho-mqtt`, then `python3 scripts/pair.py <TV-IP>`. Write the PIN from the TV into `~/.tinytv/pin.txt`.
5. Make a `.p12` for the core (password `tinytv`):

   ```bash
   mkdir -p "$HOME/Library/Application Support/tinyTV"
   openssl pkcs12 -export -in ~/.tinytv/certs/rcm_certchain_pem.cer -inkey ~/.tinytv/certs/rcm_pem_privkey.pkcs8 -out ~/Library/Application\ Support/tinyTV/remotenow.p12 -passout pass:tinytv
   ```

6. Use the same `client_id` in `config.json` as in pairing (default `tinytv_core`).

Measured on a 55A56EEVS (transport_protocol 1140): only the legacy login `hisenseservice` with this certificate
works; after pairing no token is needed. Other firmware may differ.
