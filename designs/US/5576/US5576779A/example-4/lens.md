# Zoom lens, 9 elements, 36.2 to 67.9 mm, f/3.7 to 6.4

- lens: US5576779A/example-4
- source: US5576779A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.2 to 67.9
- f_number: 3.7 to 6.4
- half_field_deg: 30.85 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 9 elements and one
aspheric surface. The focal length is 36.2 to 67.9 mm at f/3.7 to 6.4, with a half field of 30.85 to
17.65 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.7 | 30.85 | 6.41 | 8.84 | 9.930363 |
| 2 | 67.9 | 6.4 | 17.65 | 1.52 | 2.31 | 37.00819 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.97 | 1.1 | 1.6968 / 55.5 | element 1 |
| 2 | 33.05 | 0.1 | air |  |
| 3 | 19.72 | 2.4 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 36.35 | d4 | air |  |
| 5 | 21.83 | 3.67 | 1.6228 / 57 | element 3 |
| 6 | -39.04 | 0.15 | air |  |
| 7 | 12.8 | 2.09 | 1.57135 / 53 | element 4 |
| 8 | 27.43 | 0.91 | air |  |
| 9 | -40.62 | 2.59 | 1.84666 / 23.9 | element 5 |
| 10 | 13.85 | 0.78 | air |  |
| 11 | 21.04 | 2.5 | 1.68893 / 31.1 | element 6 |
| 12 | -23.56 | 1.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -27.74 | 2.87 | 1.76182 / 26.6 | element 7 |
| 15 | -12.5 | 1.44 | air |  |
| 16 | -11.38 | 1 | 1.834 / 37.2 | element 8 |
| 17 | -37.44 | 2.8 | air |  |
| 18 | -13.28 | 1.2 | 1.60311 / 60.7 | element 9 |
| 19 | -22.7 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.04E-05 | -1.44E-05 | 5.8E-07 | -1.93E-07 | 3.8E-09 | 2.39E-10 | 3.3E-11 |

| surface | A10 |
|---|---|
| 3 | -4.74E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent prints A', B', C', D' without saying what they are. They are read as the terms
  of r^3, r^5, r^7 and r^9: with these the lens has a sharp focus.
