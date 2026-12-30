# TV camera zoom lens, 21 elements, 8.75 to 126.9 mm, f/1.7

- lens: US5703725A/example-2
- source: US5703725A
- example: Working example 2 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 126.9
- f_number: 1.72 to 1.92
- half_field_deg: 32.6 to 2.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact high-performance zoom lens". It has 21
elements with spherical surfaces only. The focal length is 8.75 to 126.9 mm at f/1.72 to 1.92, with
a half field of 32.6 to 2.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | 32.6 | 0.6064 | 56.4893 | 1.6061 | 2.7134 |
| 2 | 40 | 1.72 | 7.95 | 38.9896 | 12.241 | 7.4739 | 2.7134 |
| 3 | 126.9 | 1.92 | 2.55 | 51.9911 | 3.1886 | 3.5221 | 2.7134 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2009.0255 | 2.6 | 1.7552 / 27.61 | element 1 |
| 2 | 114.1286 | 5.6381 | air |  |
| 3 | 217.5082 | 11.75 | 1.43875 / 94.97 | element 2 |
| 4 | -152.9623 | 7.2466 | air |  |
| 5 | 90.5545 | 12.5 | 1.49782 / 82.52 | element 3 |
| 6 | -363.6357 | 0.1 | air |  |
| 7 | 57.1644 | 7.95 | 1.5924 / 68.33 | element 4 |
| 8 | 144.4734 | d8 | air |  |
| 9 | 145 | 0.9 | 1.840421 / 43.35 | element 5 |
| 10 | 17.3239 | 5.8 | air |  |
| 11 | -50.0122 | 0.9 | 1.840421 / 43.35 | element 6 |
| 12 | 27.9469 | 0.1 | air |  |
| 13 | 23.1761 | 6.3 | 1.6727 / 32.17 | element 7 |
| 14 | -23.7337 | 0.65 | air |  |
| 15 | -20.2516 | 1 | 1.86994 / 39.82 | element 8 |
| 16 | 28 | 3.4 | 1.860741 / 23.01 | element 9 |
| 17 | -109.8183 | d17 | air |  |
| 18 | -29.2506 | 1 | 1.840421 / 43.35 | element 10 |
| 19 | 46.8024 | 3.4 | 1.860741 / 23.01 | element 11 |
| 20 | -219.4448 | d20 | air |  |
| 21 | infinity | 4.6 | air | stop |
| 22 | -69.196 | 3.9 | 1.51823 / 58.9 | element 12 |
| 23 | -31.1338 | 0.2 | air |  |
| 24 | 66.2411 | 6 | 1.49782 / 82.52 | element 13 |
| 25 | -87.2663 | 0.2 | air |  |
| 26 | 68.8613 | 5.4 | 1.4645 / 65.77 | element 14 |
| 27 | -139.681 | 3.8 | air |  |
| 28 | -51.3652 | 2 | 1.79504 / 28.39 | element 15 |
| 29 | -85.6608 | 33.7995 | air |  |
| 30 | 60.957 | 5.8 | 1.4645 / 65.77 | element 16 |
| 31 | -53.761 | 0.8 | air |  |
| 32 | -68.274 | 1.7 | 1.86994 / 39.82 | element 17 |
| 33 | 46.7517 | 7.4 | 1.4645 / 65.77 | element 18 |
| 34 | -41.3056 | 0.2 | air |  |
| 35 | 119.565 | 6.3 | 1.50137 / 56.41 | element 19 |
| 36 | -30.7503 | 1.7 | 1.86994 / 39.82 | element 20 |
| 37 | -147.367 | 0.2 | air |  |
| 38 | 38.4765 | 4.6 | 1.4645 / 65.77 | element 21 |
| 39 | -352.1965 | 10 | air |  |
| 40 | infinity | 33.5 | 1.5592 / 53.87 | color separating prism and filters |
| 41 | infinity | 12.7 | 1.5168 / 64.1 | color separating prism and filters |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | Working example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.7134 | mm | 0.02 | printed | Working example 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Working example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.7134 | mm | 0.02 | printed | Working example 2 in text.md |
| f_3 | focal length | position 3 | 126.9 | mm | 0.508 | printed | Working example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.7134 | mm | 0.02 | printed | Working example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass block at the end stands for the prism that splits the colors.
- Surface 11 has the Abbe number 46.35 in the text; the same glass has 43.35 everywhere else, which
  is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
