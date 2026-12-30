# Zoom lens, 10 elements, 29 to 87 mm, f/3.7 to 6

- lens: US6809880B2/table-1
- source: US6809880B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.7 to 6
- half_field_deg: 38.3 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 29 to 87 mm at f/3.7 to 6, with a half field of 38.3 to
13.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 11, at the distance s11 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | s11 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.7 | 38.3 | 35.76 | 4.15 | 2.655 | 9.15 | 36.677923 |
| 2 | 52.42 | 4.6 | 22.2 | 12.14 | 7.31 | 5.815 | 5.99 | 51.731814 |
| 3 | 87 | 6 | 13.7 | 1.2 | 11.46 | 9.965 | 1.84 | 71.504795 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.545 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 22.369 | 7.93 | air |  |
| 3 | 777.868 | 1.3 | 1.58913 / 61.2 | element 2 |
| 4 | 34.106 | 0.7 | air |  |
| 5 | 28.951 | 3.45 | 1.84666 / 23.8 | element 3 |
| 6 | 44.321 | d6 | air |  |
| 7 | 25.401 | 3.78 | 1.58913 / 61.2 | element 4 |
| 8 | -57.053 | 0.1 | air |  |
| 9 | 32.554 | 4.26 | 1.5569 / 48.6 | element 5 |
| 10 | -26.669 | 2.2 | 1.80518 / 25.4 | element 6 |
| 11 | 164.411 | d11 | air |  |
| 12 | -48.22 | 2.5 | 1.80518 / 25.4 | element 7 |
| 13 | -15 | 1.1 | 1.72 / 43.7 | element 8 |
| 14 | 43.891 | d14 | air |  |
| 15 | -264.346 | 3.35 | 1.7725 / 49.6 | element 9 |
| 16 | -19.417 | 0.9 | air |  |
| 17 | -14.553 | 1.2 | 1.80518 / 25.4 | element 10 |
| 18 | -23.594 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 52.42 | mm | 0.21 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.69 | mm | 0.147 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 17 is printed as 14.553 and taken as -14.553 (sign
  lost). Then the printed focal length 29.00 and back focus 36.69 follow. As printed, neither does.
- Misprints corrected: the space 6 is printed as 7.01 in the middle and 2.50 at the long end. 12.14
  and 1.20 are used. They were calculated from the printed focal lengths, and with them the printed
  back focus follows too (51.74 and 71.51). In the first position the printed space is right.
- Stop: the patent puts it 1.495 in front of surface 12. s11 is calculated from this and d11.
