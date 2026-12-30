# Zoom lens, 12 elements, 6.57 to 64.6 mm, f/3.61 to 5.67

- lens: US7894135B2/example-3
- source: US7894135B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 64.6
- f_number: 3.61 to 5.67
- half_field_deg: 27.05 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 12 elements and 2 aspheric surfaces. The focal length is 6.57 to 64.6 mm
at f/3.61 to 5.67, with a half field of 27.05 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.57 | 3.61 | 27.05 | 0.7 | 20.08 | 1.5 | 6.31 | 5.88 | 1.503926 |
| 2 | 31.79 | not given | not given | 14.46 | 3.81 | 4 | 3.94 | 8.26 | 1.507194 |
| 3 | 64.6 | 5.67 | 2.95 | 19.3 | 1.48 | 1.5 | 9.45 | 2.74 | 1.502043 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.754 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 21.303 | 4 | 1.496999 / 81.5 | element 2 |
| 3 | -213.917 | 0.1 | air |  |
| 4 | 19.936 | 2.4 | 1.603112 / 60.6 | element 3 |
| 5 | 53.974 | d5 | air |  |
| 6 | 43.683 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 5.931 | 2.91 | air |  |
| 8 | -30.281 | 0.6 | 1.696797 / 55.5 | element 5 |
| 9 | 19.484 | 0.4 | air |  |
| 10 | 10.996 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 28.689 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 10.406 | 2 | 1.6935 / 53.2 | element 7 |
| 14 | -34.905 | 3.21 | air | asphere |
| 15 | 63.429 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 8.202 | 0.18 | air |  |
| 17 | 11.588 | 2.1 | 1.603112 / 60.6 | element 9 |
| 18 | -16.225 | d18 | air |  |
| 19 | -26.281 | 1 | 1.496999 / 81.5 | element 10 |
| 20 | 10.539 | d20 | air | asphere |
| 21 | 13.631 | 2.9 | 1.804 / 46.6 | element 11 |
| 22 | -19.551 | 0.6 | 1.92286 / 18.9 | element 12 |
| 23 | -51.178 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -128.214 | -1.60916E-04 | 1.45672E-05 | -3.28183E-07 |
| 20 | -1.29868 | 4.10305E-05 | 1.05034E-06 | -3.84822E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 31.79 | mm | 0.127 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 64.6 | mm | 0.258 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
