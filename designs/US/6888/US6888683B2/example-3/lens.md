# Zoom lens, 8 elements, 6 to 18.11 mm, f/2.55 to 4.8

- lens: US6888683B2/example-3
- source: US6888683B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 18.11
- f_number: 2.55 to 4.8
- half_field_deg: 33 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 8 elements and
2 aspheric surfaces. The focal length is 6 to 18.11 mm at f/2.55 to 4.8, with a half field of 33 to
12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.55 | 33 | 19.86 | 5.75 | 1 | 2.567234 |
| 2 | 10.3 | not given | not given | 8.17 | 7.4 | 7.1 | 2.561035 |
| 3 | 18.11 | 4.8 | 12.15 | 0.99 | 1.17 | 18.5 | 2.555933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.524 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 7.807 | 1.66 | air |  |
| 3 | 14.035 | 0.8 | 1.583126 / 59.4 | element 2 |
| 4 | 8.029 | 3.78 | air | asphere |
| 5 | 13.601 | 1.58 | 1.846659 / 23.8 | element 3 |
| 6 | 22.139 | d6 | air |  |
| 7 | 8.013 | 2.08 | 1.834807 / 42.7 | element 4 |
| 8 | 20.191 | 1.33 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 7.936 | 1.47 | 1.7433 / 49.2 | element 5, asphere |
| 11 | 46.561 | 0.7 | 1.84666 / 23.8 | element 6 |
| 12 | 5.622 | d12 | air |  |
| 13 | 14.854 | 1.64 | 1.48749 / 70.2 | element 7 |
| 14 | -93.063 | d14 | air |  |
| 15 | 10.054 | 2.3 | 1.48749 / 70.2 | element 8 |
| 16 | 42.759 | 2 | air |  |
| 17 | infinity | 2.61 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.92144E-04 | -4.99251E-06 | 2.83519E-08 | -1.67831E-09 |
| 10 | 0 | -3.21502E-04 | -9.29779E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.3 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 18.11 | mm | 0.0724 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
