# Zoom lens, 11 elements, 15.45 to 44.45 mm, f/3.6 to 6.44

- lens: US10175464B2/embodiment-4
- source: US10175464B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 44.45
- f_number: 3.6 to 6.44
- half_field_deg: 41.48 to 17.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 6 aspheric surfaces. The focal length is 15.45 to 44.45
mm at f/3.6 to 6.44, with a half field of 41.48 to 17.08 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 3.6 | 41.48 | 25.44 | 1.91 | 5.48 | 3.39 | 0.2 |
| 2 | 30 | 4.96 | 24.48 | 6.72 | 3.26 | 4.13 | 15.23 | 0.36 |
| 3 | 44.45 | 6.44 | 17.08 | 1.06 | 3.73 | 3.66 | 28.39 | 0.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.664 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 12.627 | 7.62 | air |  |
| 3 | -365.132 | 2.2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 95.712 | 0.2 | air | asphere |
| 5 | 34.383 | 2.29 | 1.92286 / 18.9 | element 3 |
| 6 | 66.275 | d6 | air |  |
| 7 | 218.891 | 1.45 | 1.48749 / 70.2 | element 4 |
| 8 | -47.062 | 1 | air |  |
| 9 | 12.284 | 3.21 | 1.804 / 46.6 | element 5 |
| 10 | -178.97 | 0.93 | 1.85478 / 24.8 | element 6 |
| 11 | 20.858 | 1.75 | air |  |
| 12 | infinity | 1.65 | air | stop |
| 13 | 50.981 | 1.75 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -28.637 | d14 | air | asphere |
| 15 | 57.145 | 0.7 | 1.90043 / 37.4 | element 8 |
| 16 | 15.534 | d16 | air |  |
| 17 | -319.094 | 1.3 | 1.58313 / 59.4 | element 9, asphere |
| 18 | 77.888 | d18 | air | asphere |
| 19 | -162.091 | 4.34 | 1.497 / 81.5 | element 10 |
| 20 | -26.874 | d20 | air |  |
| 21 | -80.347 | 1.75 | 1.48749 / 70.2 | element 11 |
| 22 | -52.933 | 0.2 | air |  |
| 23 | infinity | 10.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.55238E-06 | -3.21502E-07 | 2.74404E-09 | -1.64579E-13 | -1.00602E-13 |
| 4 | 0 | -1.69147E-05 | -5.06238E-07 | 5.40121E-09 | -3.32736E-11 | 1.48612E-14 |
| 13 | 0 | -1.66973E-04 | 1.77165E-06 | 2.6285E-08 | 1.82226E-09 | 0 |
| 14 | 0 | -1.11256E-05 | 4.34942E-06 | -6.18787E-08 | 3.78756E-09 | 0 |
| 17 | 0 | 9.64771E-05 | 3.03837E-06 | -4.78864E-07 | 1.66718E-08 | -2.01125E-10 |
| 18 | 0 | 1.45183E-04 | 1.26567E-06 | -2.779E-07 | 8.50856E-09 | -8.78053E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 10.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 10.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 10.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
