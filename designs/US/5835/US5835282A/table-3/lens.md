# Zoom lens, 17 elements, 76.5 to 147 mm, f/2

- lens: US5835282A/table-3
- source: US5835282A
- example: Table 3, in text.md
- type: zoom lens
- elements: 17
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

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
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

| position | focal length | F-number | half field (deg) | d7 | d13 | d22 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.5 | 2 | 16.5 | 6.86 | 39.87 | 15.83 | 14.08 | 43.35213 |
| 2 | 105 | 2 | not given | 21.6 | 26.72 | 14.88 | 15.03 | 41.64896 |
| 3 | 147 | 2 | 8 | 30.71 | 2.5 | 4.5 | 25.42 | 56.73562 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.37 | 6.47 | 1.74809 / 52.3 | element 1 |
| 2 | 491.66 | 0.1 | air |  |
| 3 | 101.64 | 8.06 | 1.49782 / 82.5 | element 2 |
| 4 | -1199.3 | 4.7 | air |  |
| 5 | -1569.8 | 1.5 | 1.79504 / 28.5 | element 3 |
| 6 | 115.3 | 5.26 | 1.49782 / 82.5 | element 4 |
| 7 | 2311.9 | d7 | air |  |
| 8 | 358.3 | 3.73 | 1.86074 / 23 | element 5 |
| 9 | -131.92 | 1.5 | 1.79668 / 45.3 | element 6 |
| 10 | 79.29 | 5.77 | air |  |
| 11 | -73.33 | 1.5 | 1.8041 / 46.5 | element 7 |
| 12 | 54.22 | 4.03 | 1.80518 / 25.4 | element 8 |
| 13 | 220.91 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -278.03 | 1.5 | 1.80518 / 25.4 | element 9 |
| 16 | 113.69 | 6.53 | 1.74809 / 52.3 | element 10 |
| 17 | -73.83 | 0.1 | air |  |
| 18 | 132.15 | 3.49 | 1.796681 / 45.3 | element 11 |
| 19 | -470.58 | 0.1 | air |  |
| 20 | 50.32 | 6.88 | 1.74809 / 52.3 | element 12 |
| 21 | -304.05 | 1.6 | 1.80518 / 25.4 | element 13 |
| 22 | 98.07 | d22 | air |  |
| 23 | -156.37 | 3.43 | 1.80518 / 25.4 | element 14 |
| 24 | -55.2 | 3.78 | 1.64 / 60 | element 15 |
| 25 | 43 | d25 | air |  |
| 26 | 166.07 | 5.54 | 1.8041 / 46.5 | element 16 |
| 27 | -38.32 | 1.5 | 1.80518 / 25.4 | element 17 |
| 28 | -90.59 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.5 | mm | 0.306 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The field is the one the patent names for the invention as a whole, not next to the table.
