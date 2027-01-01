# Document Search
This script creates an index of all PDF and text files to enable fast document searches.

## Requirements
- jaconv
- pymupdf
```sh
pip install jaconv pymupdf
```

## Usage
1. Grant execute permission
   ```sh
   chmod +x search
   ```
2. Build an index
   ```sh
   ./search -b /path/to/target/directory
   ```
3. Search as follows:
   ```sh
   ./search [query]
   ```

## Examples
```sh
./search -b ~/Documents
./search "Faraday's Law"
./search "inductance"
```
