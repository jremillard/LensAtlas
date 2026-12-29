# Zoom lens, 18 elements, 76.5 to 147 mm, f/2

- lens: US5835282A/table-4
- source: US5835282A
- example: Table 4, in text.md
- type: zoom lens
- elements: 18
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

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements with
spherical surfaces only. The focal length is 76.5 to 147 mm at f/2, with a half field of 16.5 to 8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d26 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 2 | 16.5 | 8.89 | 38.26 | 17.51 | 4.46 | 41.22464 |
| 2 | 105 | 2 | not given | 23.84 | 25.71 | 15.86 | 6.1 | 38.77632 |
| 3 | 147 | 2 | 8 | 32.44 | 3.5 | 2.65 | 19.32 | 52.37044 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.13 | 7 | 1.64006 / 60 | element 1 |
| 2 | 545.96 | 0.2 | air |  |
| 3 | 116.07 | 8.1 | 1.49782 / 82.5 | element 2 |
| 4 | -5277.4 | 0.2 | air |  |
| 5 | 905.78 | 3 | 1.69895 / 30 | element 3 |
| 6 | 101.79 | 0.2 | air |  |
| 7 | 78.2 | 7.2 | 1.49782 / 82.5 | element 4 |
| 8 | 1017.9 | d8 | air |  |
| 9 | -423.27 | 1.4 | 1.64006 / 60.6 | element 5 |
| 10 | 54.04 | 3.3 | 1.86074 / 23 | element 6 |
| 11 | 71.6 | 6.2 | air |  |
| 12 | -81.94 | 1.4 | 1.74809 / 52.3 | element 7 |
| 13 | 54.45 | 3.4 | 1.80518 / 25.4 | element 8 |
| 14 | 171.39 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 494.18 | 6 | 1.603 / 65.4 | element 9 |
| 17 | -54.94 | 2 | 1.80518 / 25.4 | element 10 |
| 18 | -79.48 | 0.2 | air |  |
| 19 | 86.49 | 4.2 | 1.74809 / 52.3 | element 11 |
| 20 | -989.48 | 0.2 | air |  |
| 21 | 49.69 | 5.5 | 1.74809 / 52.3 | element 12 |
| 22 | 132.19 | 1.5 | air |  |
| 23 | 511.65 | 1.5 | 1.80518 / 25.4 | element 13 |
| 24 | 51.74 | 2.62 | air |  |
| 25 | 94.7 | 3.18 | 1.8041 / 46.5 | element 14 |
| 26 | 457.92 | d26 | air |  |
| 27 | -456.79 | 1.5 | 1.6172 / 54 | element 15 |
| 28 | 28.98 | 3.6 | 1.80518 / 25.4 | element 16 |
| 29 | 38.49 | d29 | air |  |
| 30 | 105.54 | 6.8 | 1.74809 / 52.3 | element 17 |
| 31 | -50 | 1.5 | 1.69911 / 27.8 | element 18 |
| 32 | -123.06 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
