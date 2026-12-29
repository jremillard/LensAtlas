# Zoom lens, 18 elements, 82.4 to 194 mm, f/4.14 to 5.73

- lens: US5920435A/table-8
- source: US5920435A
- example: Table 8, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 194
- f_number: 4.14 to 5.73
- half_field_deg: 14.4 to 6.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 82.4 to 194 mm at f/4.14 to 5.73, with a half field of 14.4 to
6.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.14 | 14.4 | 2.01116 | 2.05261 | 40.31604 | 51.033637 |
| 2 | 135 | 5.1 | 8.9 | 2.90403 | 6.74308 | 17.41585 | 68.351351 |
| 3 | 194 | 5.73 | 6.25 | 2.01106 | 11.4557 | 1.74949 | 80.198875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.1784 | 2.5 | 1.86074 / 23.01 | element 1 |
| 2 | 49.0701 | 4.1 | air |  |
| 3 | 106.7865 | 8.1 | 1.86074 / 23.01 | element 2 |
| 4 | -106.7865 | 0.5 | air |  |
| 5 | 1559.0379 | 1.8 | 1.6172 / 54.01 | element 3 |
| 6 | 53.5159 | 9.6 | air |  |
| 7 | -45.7095 | 1.8 | 1.79504 / 28.56 | element 4 |
| 8 | -171.4311 | 0.1 | air |  |
| 9 | 100.4498 | 3.6 | 1.78472 / 25.8 | element 5 |
| 10 | 298.8453 | d10 | air |  |
| 11 | 123.6358 | 5 | 1.7481 / 52.3 | element 6 |
| 12 | -123.6358 | 0.1 | air |  |
| 13 | 75.6267 | 1.8 | 1.78472 / 25.8 | element 7 |
| 14 | 31.3233 | 7.5 | 1.64 / 60.03 | element 8 |
| 15 | 284.6918 | 0.1 | air |  |
| 16 | 70.5329 | 3.3 | 1.48749 / 70.41 | element 9 |
| 17 | 401.6337 | d17 | air |  |
| 18 | 307.8626 | 1.6 | 1.80411 / 46.54 | element 10 |
| 19 | 21.1462 | 5.4 | 1.80458 / 25.5 | element 11 |
| 20 | 60.0066 | 2.9 | air |  |
| 21 | -68.4511 | 1.6 | 1.80411 / 46.54 | element 12 |
| 22 | 179.6301 | d22 | air |  |
| 23 | infinity | 1 | air | stop |
| 24 | 163.235 | 3.7 | 1.6968 / 55.6 | element 13 |
| 25 | -91.5164 | 0.1 | air |  |
| 26 | 27.283 | 7.4 | 1.48749 / 70.41 | element 14 |
| 27 | -44.9905 | 1.4 | 1.80384 / 33.89 | element 15 |
| 28 | 32.311 | 4.9 | 1.48749 / 70.41 | element 16 |
| 29 | 260.2126 | 15.6 | air |  |
| 30 | 145.3796 | 5.8 | 1.74077 / 27.63 | element 17 |
| 31 | -45.9845 | 14.1 | air |  |
| 32 | -23.6299 | 1.4 | 1.80411 / 46.54 | element 18 |
| 33 | -120.0792 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | lens table of Table 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.03263 | mm | 0.204 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Table 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.34949 | mm | 0.273 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | lens table of Table 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.19619 | mm | 0.321 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
