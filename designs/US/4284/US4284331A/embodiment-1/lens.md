# Zoom lens, 24 elements, 11.045 to 86.154 mm

- lens: US4284331A/embodiment-1
- source: US4284331A
- example: the first lens table in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.045 to 86.154
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic objective having a focusing
control with prevention of change in angular field of view". It has 24 elements with spherical
surfaces only. The focal length is 11.045 to 86.154 mm, with a half field of 35.9 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 26. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d14 | d22 | d25 | d42 |
|---|---|---|---|---|---|---|
| 1 | 11.045 | 35.9 | 0.92779 | 0.62761 | 54.9373 | 60.11002 |
| 2 | 86.154 | not given | 54.7708 | 0.5218 | 1.2002 | 60.10989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.33298 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 39.88813 | 18.58761 | air |  |
| 3 | -133.93909 | 2.2 | 1.64 / 60.1 | element 2 |
| 4 | 104.06383 | 0.2 | air |  |
| 5 | 63.58064 | 5.42088 | 1.7552 / 27.5 | element 3 |
| 6 | 119.05223 | 6.93229 | air |  |
| 7 | -256.14867 | 6.05204 | 1.64 / 60.1 | element 4 |
| 8 | -71.71888 | 9.98259 | air |  |
| 9 | 91.28432 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 44.16668 | 0.29994 | air |  |
| 11 | 45.30824 | 10.69966 | 1.64 / 60.1 | element 6 |
| 12 | 10744.5407 | 0.2 | air |  |
| 13 | 61.84505 | 8.20348 | 1.64 / 60.1 | element 7 |
| 14 | -341.46622 | d14 | air |  |
| 15 | 49.105 | 1 | 1.7725 / 49.6 | element 8 |
| 16 | 18.1 | 6.73 | air |  |
| 17 | -95.897 | 5 | 1.51118 / 51 | element 9 |
| 18 | -15.39 | 0.8 | 1.7725 / 49.6 | element 10 |
| 19 | 107.35 | 3.298 | air |  |
| 20 | -18.394 | 0.8 | 1.6968 / 55.5 | element 11 |
| 21 | 171.64 | 2.74 | 1.92286 / 21.3 | element 12 |
| 22 | -42.333 | d22 | air |  |
| 23 | -205.29 | 5.8 | 1.56873 / 63.1 | element 13 |
| 24 | -20.116 | 1.3 | 1.80518 / 25.4 | element 14 |
| 25 | -26.749 | d25 | air |  |
| 26 | infinity | 1.2 | air |  |
| 27 | 39.931 | 8.64 | 1.6398 / 34.5 | element 15 |
| 28 | -46.851 | 1.4 | 1.7725 / 49.6 | element 16 |
| 29 | 47.16 | 5.3 | air |  |
| 30 | 309.498 | 6.54 | 1.48749 / 70.1 | element 17 |
| 31 | -38.2234 | 1.4 | 1.8061 / 40.9 | element 18 |
| 32 | -79.465 | 0.29 | air |  |
| 33 | 432.87 | 4.43 | 1.51633 / 64.1 | element 19 |
| 34 | -89.339 | 18.4 | air |  |
| 35 | 92.898 | 8.8 | 1.48749 / 70.1 | element 20 |
| 36 | -31.676 | 1.5 | 1.8061 / 40.9 | element 21 |
| 37 | 79.137 | 0.3 | air |  |
| 38 | 57.145 | 8.69 | 1.51633 / 64.1 | element 22 |
| 39 | -46.053 | 0.2 | air |  |
| 40 | 56.224 | 1.4 | 1.7725 / 49.6 | element 23 |
| 41 | 26.287 | 10.76 | 1.51633 / 64.1 | element 24 |
| 42 | -87.856 | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.045 | mm | 0.0442 | printed | the first lens table in text.md |
| f_2 | focal length | position 2 | 86.154 | mm | 0.345 | printed | the first lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indexes with two decimals only. Together with the printed Abbe numbers they
  name one glass each, and the full index of that glass is used here. With them both focal lengths
  fit within 0.01 % and the image stays in place, which proves the choice.
- The radius of surface 4 is printed as 164.06383. Used here: 104.06383. With it both focal lengths
  come out as printed in all digits; with 164 they are 11 and 112 % off.
- The plane surface 26 without glass is probably the diaphragm; in the second table the text says so
  of the same place.
- The table was read by an AI from the text of the patent and traced before it was taken.
