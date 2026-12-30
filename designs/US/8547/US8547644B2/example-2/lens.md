# Zoom lens, 10 elements, 18.2 to 43.61 mm, f/3.3 to 5.88

- lens: US8547644B2/example-2
- source: US8547644B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 43.61
- f_number: 3.3 to 5.88
- half_field_deg: 34.04 to 17.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus with
zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 18.2 to 43.61 mm at
f/3.3 to 5.88, with a half field of 34.04 to 17.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.3 | 34.04 | 14.96 | 12.67 | 2.85 | 0.992926 |
| 2 | 31.06 | 4.59 | 23.74 | 4.69 | 12.8 | 9.98 | 0.969862 |
| 3 | 43.61 | 5.88 | 17.39 | 0.76 | 12.66 | 17.37 | 0.97082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.788 | 1.14 | 1.7725 / 49.6 | element 1 |
| 2 | 14.298 | 4.29 | air |  |
| 3 | 27.428 | 2.28 | 1.83917 / 23.9 | element 2, asphere |
| 4 | 86.749 | d4 | air |  |
| 5 | 17.305 | 2.28 | 1.59201 / 67 | element 3, asphere |
| 6 | -317.878 | 0.1 | air |  |
| 7 | 10.898 | 2.66 | 1.48749 / 70.2 | element 4 |
| 8 | -225.93 | 0.76 | 1.84666 / 23.9 | element 5 |
| 9 | 33.841 | 2.33 | air |  |
| 10 | -14.544 | 1.52 | 1.7433 / 49.3 | element 6 |
| 11 | 89.21 | 0.57 | air | asphere |
| 12 | infinity | 0.57 | air | stop |
| 13 | 20.674 | 3.04 | 1.48749 / 70.2 | element 7 |
| 14 | -11.176 | d14 | air |  |
| 15 | -9.217 | 2.28 | 1.94595 / 18 | element 8 |
| 16 | -9.153 | 0 | air |  |
| 17 | -9.153 | 1.14 | 1.883 / 40.8 | element 9 |
| 18 | -24.477 | d18 | air |  |
| 19 | -107.212 | 2.28 | 1.6968 / 55.5 | element 10 |
| 20 | -37.044 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.31943E-05 | 7.55325E-08 | -1.31819E-10 | 1.88226E-12 |
| 5 | 0 | 6.3807E-05 | 4.19393E-07 | 2.02153E-10 | 1.94311E-11 |
| 11 | 0 | 2.80499E-04 | 1.87534E-06 | -6.89355E-08 | 1.24876E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 31.06 | mm | 0.124 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 43.61 | mm | 0.174 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
