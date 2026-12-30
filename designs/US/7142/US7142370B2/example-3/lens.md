# Telephoto zoom lens, 24 elements, 204 to 392 mm, f/4.08

- lens: US7142370B2/example-3
- source: US7142370B2
- example: Example 3, table 3 in text.md
- type: telephoto zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 204 to 392
- f_number: 4.08
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 24 elements
with spherical surfaces only. The focal length is 204 to 392 mm at f/4.08. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d14 | d16 | d23 | d28 | d47 |
|---|---|---|---|---|---|---|---|---|
| 1 | 204 | 4.08 | 72.98056 | 28.12323 | 6.67272 | 24.24142 | 44.83193 | 85.01905 |
| 2 | 300 | not given | 72.98056 | 28.12323 | 48.23853 | 13.66375 | 13.8438 | 85.01904 |
| 3 | 392 | 4.08 | 72.98056 | 28.12323 | 69.05568 | 3.51157 | 3.17881 | 85.01906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.12 | plate |
| 2 | infinity | 1.2 | air |  |
| 3 | 374.1092 | 5.3 | 1.80384 / 33.89 | element 1 |
| 4 | 154.7822 | 19 | 1.49782 / 82.56 | element 2 |
| 5 | -821.8595 | 0.2 | air |  |
| 6 | 158.3504 | 11.5 | 1.49782 / 82.56 | element 3 |
| 7 | 579.5842 | 0.2 | air |  |
| 8 | 194.6656 | 11 | 1.49782 / 82.56 | element 4 |
| 9 | 1705.8611 | d9 | air |  |
| 10 | -303.7329 | 2.9 | 1.788 / 47.38 | element 5 |
| 11 | 144.5685 | 9 | air |  |
| 12 | -316.2813 | 4 | 1.84666 / 23.78 | element 6 |
| 13 | -206.3012 | 2.9 | 1.603 / 65.47 | element 7 |
| 14 | 461.6225 | d14 | air |  |
| 15 | -1259.1676 | 5.4 | 1.84042 / 43.35 | element 8 |
| 16 | -127.2577 | d16 | air |  |
| 17 | -401.4289 | 1.9 | 1.6968 / 55.52 | element 9 |
| 18 | 134.8197 | 2.05 | air |  |
| 19 | 662.6791 | 4.5 | 1.84666 / 23.78 | element 10 |
| 20 | -77.1176 | 1.9 | 1.64 / 60.09 | element 11 |
| 21 | 87.7254 | 3.94 | air |  |
| 22 | -60.1053 | 1.9 | 1.64 / 60.09 | element 12 |
| 23 | -205.3204 | d23 | air |  |
| 24 | 345.5976 | 3.5 | 1.603 / 65.47 | element 13 |
| 25 | -345.5976 | 0.5 | air |  |
| 26 | 971.0425 | 6 | 1.603 / 65.47 | element 14 |
| 27 | -45.2978 | 1.9 | 1.79504 / 28.55 | element 15 |
| 28 | -87.2469 | d28 | air |  |
| 29 | infinity | 1 | air | stop |
| 30 | 118.1376 | 2 | 1.80384 / 33.89 | element 16 |
| 31 | 73.2281 | 4.5 | 1.603 / 65.47 | element 17 |
| 32 | -646.0891 | 0.1 | air |  |
| 33 | 65.4667 | 4 | 1.603 / 65.47 | element 18 |
| 34 | 159.639 | 22 | air |  |
| 35 | infinity | 2.44 | air |  |
| 36 | 440.216 | 3.3 | 1.84666 / 23.78 | element 19 |
| 37 | -72.192 | 1.6 | 1.741 / 52.67 | element 20 |
| 38 | 57.121 | 4.5 | air |  |
| 39 | -462.274 | 1.6 | 1.741 / 52.67 | element 21 |
| 40 | 110.561 | 4.66 | air |  |
| 41 | 302.8573 | 4 | 1.49782 / 82.56 | element 22 |
| 42 | -90.4568 | 0.1 | air |  |
| 43 | 67.4726 | 6.5 | 1.64 / 60.09 | element 23 |
| 44 | -67.4726 | 1.7 | 1.84666 / 23.78 | element 24 |
| 45 | 508.2043 | 3 | air |  |
| 46 | infinity | 2 | 1.5168 / 64.12 | plate |
| 47 | infinity | d47 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 204 | mm | 0.816 | printed | Example 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 85.01905 | mm | 1.224 | printed | Example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 300 | mm | 1.2 | printed | Example 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 85.01904 | mm | 1.8 | printed | Example 3, table 3 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | Example 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 85.01906 | mm | 2.352 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the spaces for the closest distance; focusing moves only the lens group in
  front of the second variable space.
- The table was read by an AI from the text of the patent and traced before it was taken.
