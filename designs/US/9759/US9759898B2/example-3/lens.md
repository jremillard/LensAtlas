# Zoom lens, 16 elements, 72.002 to 291.527 mm, f/4.57 to 5.88

- lens: US9759898B2/example-3
- source: US9759898B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.002 to 291.527
- f_number: 4.57 to 5.88
- half_field_deg: 6.66 to 1.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
method for manufacturing zooming optical system". It has 16 elements with spherical surfaces only.
The focal length is 72.002 to 291.527 mm at f/4.57 to 5.88, with a half field of 6.66 to 1.63
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 72.0016 | 4.57 | 6.66 | 13.8517 | 37.6954 | 4.3718 | 34.794799 |
| 2 | 134.90047 | 5.23 | 3.52 | 32.839 | 24.1295 | 9.0857 | 36.366389 |
| 3 | 291.52685 | 5.88 | 1.63 | 39.1786 | 3.5589 | 10.1331 | 63.77181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.5729 | 4.9391 | 1.618 / 63.34 | element 1 |
| 2 | 242.2515 | 0.1 | air |  |
| 3 | 68.5288 | 2 | 1.79504 / 28.69 | element 2 |
| 4 | 43.5194 | 8.9614 | 1.437 / 95 | element 3 |
| 5 | -923.9102 | d5 | air |  |
| 6 | -119.3859 | 1.1 | 1.7725 / 49.62 | element 4 |
| 7 | 19.584 | 4.5214 | 2.00069 / 25.46 | element 5 |
| 8 | 57.0529 | 2.2358 | air |  |
| 9 | -62.2506 | 1.1 | 1.816 / 46.59 | element 6 |
| 10 | 66.2517 | d10 | air |  |
| 11 | 104.7514 | 3.255 | 1.603 / 65.44 | element 7 |
| 12 | -65.167 | d12 | air |  |
| 13 | 28.7674 | 4.3441 | 1.48749 / 70.31 | element 8 |
| 14 | -817.1365 | 0.1 | air |  |
| 15 | 30.7933 | 4.3322 | 1.603 / 65.44 | element 9 |
| 16 | -102.2912 | 2.742 | 1.90265 / 35.73 | element 10 |
| 17 | 17.4949 | 5.2255 | 1.48749 / 70.31 | element 11 |
| 18 | 152.5309 | 2 | air |  |
| 19 | -175.9456 | 0.9 | 1.6968 / 55.52 | element 12 |
| 20 | 19.0887 | 2.3208 | 1.90265 / 35.73 | element 13 |
| 21 | 34.3897 | 14.7792 | air |  |
| 22 | infinity | 1 | air | stop |
| 23 | 46.0024 | 2.2529 | 1.834 / 37.18 | element 14 |
| 24 | -262.6865 | 10.3211 | air |  |
| 25 | 35.8678 | 5.0669 | 1.60342 / 38.03 | element 15 |
| 26 | -34.3672 | 1 | 1.883 / 40.66 | element 16 |
| 27 | 31.8293 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0016 | mm | 0.288 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.7948 | mm | 0.139 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 134.90047 | mm | 0.54 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.36639 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 291.52685 | mm | 1.17 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.77181 | mm | 0.255 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
