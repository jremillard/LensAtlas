# Zoom lens, 16 elements, 76.5 to 147 mm, f/2

- lens: US5835282A/table-2
- source: US5835282A
- example: Table 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.5 to 147
- f_number: 2
- half_field_deg: 16.5 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 76.5 to 147 mm at f/2, with a half field of 16.5 to 8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 2 | 16.5 | 3 | 44.8 | 13.54 | 10.18 | 42.08126 |
| 2 | 105 | 2 | not given | 20.68 | 26.42 | 12.55 | 11.17 | 42.63696 |
| 3 | 147 | 2 | 8 | 37.79 | 1.5 | 3.38 | 20.34 | 50.52209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.41 | 7.69 | 1.65159 / 58.4 | element 1 |
| 2 | -1970.8 | 0.1 | air |  |
| 3 | 86.56 | 7.43 | 1.49782 / 82.5 | element 2 |
| 4 | 463.18 | 6.5 | air |  |
| 5 | 596.31 | 3.5 | 1.79504 / 28.5 | element 3 |
| 6 | 100.65 | 1 | air |  |
| 7 | 118.11 | 5 | 1.49782 / 82.5 | element 4 |
| 8 | 154.94 | d8 | air |  |
| 9 | 397.38 | 3.77 | 1.86074 / 23 | element 5 |
| 10 | -131.48 | 2 | 1.64 / 60 | element 6 |
| 11 | 79.27 | 6.19 | air |  |
| 12 | -71.22 | 2 | 1.6968 / 55.6 | element 7 |
| 13 | 213.21 | d13 | air |  |
| 14 | infinity | 1.8 | air | stop |
| 15 | -193.53 | 2 | 1.79504 / 28.5 | element 8 |
| 16 | 115.26 | 6.06 | 1.74809 / 52.3 | element 9 |
| 17 | -74.31 | 0.1 | air |  |
| 18 | 172.68 | 3.5 | 1.8041 / 46.5 | element 10 |
| 19 | -228.79 | 0.1 | air |  |
| 20 | 42.8 | 8.77 | 1.67024 / 57.5 | element 11 |
| 21 | -201.62 | 2.99 | 1.79504 / 28.5 | element 12 |
| 22 | 76.04 | d22 | air |  |
| 23 | -159.38 | 4.95 | 1.68893 / 31 | element 13 |
| 24 | -41.45 | 2.23 | 1.603 / 65.4 | element 14 |
| 25 | 41.63 | d25 | air |  |
| 26 | 121.12 | 6.81 | 1.8041 / 46.5 | element 15 |
| 27 | -41.87 | 2 | 1.80518 / 25.4 | element 16 |
| 28 | -96.55 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
