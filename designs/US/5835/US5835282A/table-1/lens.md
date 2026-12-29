# Zoom lens, 15 elements, 76.5 to 147 mm, f/2

- lens: US5835282A/table-1
- source: US5835282A
- example: Table 1, in text.md
- type: zoom lens
- elements: 15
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

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements with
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d22 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 2 | 16.5 | 4.21 | 37.61 | 16.4 | 9.64 | 43.49492 |
| 2 | 105 | 2 | not given | 18.08 | 24.16 | 15.11 | 10.94 | 42.96575 |
| 3 | 147 | 2 | 8 | 28.02 | 1.19 | 2.26 | 23.79 | 56.07501 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.69 | 6.64 | 1.74809 / 52.3 | element 1 |
| 2 | 853.82 | 0.1 | air |  |
| 3 | 100 | 6.24 | 1.49782 / 82.5 | element 2 |
| 4 | 452.8 | 10.38 | air |  |
| 5 | -1222.5 | 3.5 | 1.79504 / 28.5 | element 3 |
| 6 | 123.32 | 1 | air |  |
| 7 | 144.17 | 5.62 | 1.49782 / 82.5 | element 4 |
| 8 | -312.94 | d8 | air |  |
| 9 | -442.98 | 3.72 | 1.86074 / 23 | element 5 |
| 10 | -75.83 | 2 | 1.64 / 60 | element 6 |
| 11 | 73.35 | 5.98 | air |  |
| 12 | -62.76 | 2 | 1.6968 / 55.6 | element 7 |
| 13 | 203.9 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -302.2 | 2 | 1.80518 / 25.4 | element 8 |
| 16 | 72.83 | 7.6 | 1.67024 / 57.5 | element 9 |
| 17 | -70.86 | 0.1 | air |  |
| 18 | 157.84 | 3.51 | 1.8041 / 46.5 | element 10 |
| 19 | -293.04 | 0.1 | air |  |
| 20 | 49.28 | 11.34 | 1.67024 / 57.5 | element 11 |
| 21 | 105.73 | 3.97 | 1.79504 / 28.5 | element 12 |
| 22 | 88.56 | d22 | air |  |
| 23 | -1040.7 | 3 | 1.603 / 65.4 | element 13 |
| 24 | 43.53 | d24 | air |  |
| 25 | 168.71 | 2 | 1.79504 / 28.5 | element 14 |
| 26 | 63.56 | 5.89 | 1.8041 / 46.5 | element 15 |
| 27 | -88.28 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
