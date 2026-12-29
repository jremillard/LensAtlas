# Zoom lens, 16 elements, 70 to 140 mm, f/4.64 to 5.48

- lens: US5920435A/table-3
- source: US5920435A
- example: Table 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 140
- f_number: 4.64 to 5.48
- half_field_deg: 17.5 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 70 to 140 mm at f/4.64 to 5.48, with a half field of 17.5 to 8.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d18 | d30 |
|---|---|---|---|---|---|---|
| 1 | 70 | 4.64 | 17.5 | 2.5929 | 32.1834 | 55.137403 |
| 2 | 105 | 4.91 | 11.45 | 15.28 | 15.234 | 59.399756 |
| 3 | 140 | 5.48 | 8.55 | 18.7705 | 2.826 | 68.317321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.6447 | 2 | 1.77279 / 49.45 | element 1 |
| 2 | 36.9605 | 8.6887 | air |  |
| 3 | -138.6274 | 1.8 | 1.64 / 60.03 | element 2 |
| 4 | 151.8914 | 2.6551 | air |  |
| 5 | 61.5613 | 4.7043 | 1.80458 / 25.5 | element 3 |
| 6 | 167.3722 | 2 | air |  |
| 7 | 74.581 | 5.23 | 1.64 / 60.03 | element 4 |
| 8 | -422.1466 | 0.1 | air |  |
| 9 | 65.5006 | 1.8 | 1.78472 / 25.8 | element 5 |
| 10 | 29.2835 | 7.6202 | 1.64 / 60.03 | element 6 |
| 11 | 195.1004 | 0.2 | air |  |
| 12 | 59.953 | 3.5978 | 1.48749 / 70.41 | element 7 |
| 13 | 143.2392 | d13 | air |  |
| 14 | 537.9466 | 1.4 | 1.80454 / 39.61 | element 8 |
| 15 | 18.8956 | 6.8087 | 1.80458 / 25.5 | element 9 |
| 16 | 242.2438 | 4.2297 | air |  |
| 17 | -81.0401 | 1.4 | 1.80384 / 33.89 | element 10 |
| 18 | 64.1056 | d18 | air |  |
| 19 | infinity | 1 | air | stop |
| 20 | 38.3674 | 3.9686 | 1.77279 / 49.45 | element 11 |
| 21 | -155.0001 | 2.2159 | air |  |
| 22 | 51.6311 | 4.7267 | 1.5168 / 64.1 | element 12 |
| 23 | -30.1463 | 1.4 | 1.79504 / 28.56 | element 13 |
| 24 | 22.2304 | 0.1172 | air |  |
| 25 | 21.8052 | 4.9612 | 1.48749 / 70.41 | element 14 |
| 26 | -135.3967 | 5.0107 | air |  |
| 27 | 48.0149 | 4.723 | 1.86074 / 23.01 | element 15 |
| 28 | -47.6948 | 4.2264 | air |  |
| 29 | -32.3971 | 1.4 | 1.80411 / 46.54 | element 16 |
| 30 | 37.9077 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
