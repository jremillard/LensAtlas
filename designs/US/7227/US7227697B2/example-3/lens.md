# Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.87

- lens: US7227697B2/example-3
- source: US7227697B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 10.8
- f_number: 2.8 to 4.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and electronics
incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length is 3.6 to 10.8
mm at f/2.8 to 4.87. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2.8 | not given | 4.56 | 0.39 | 0.8 | 0.510841 |
| 2 | 6.235 | 3.77 | not given | 2.24 | 0.47 | 3.04 | 0.445883 |
| 3 | 10.8 | 4.87 | not given | 0.22 | 0.94 | 4.59 | 0.408863 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.428 | 0.5 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 5.853 | d2 | air | asphere |
| 3 | infinity | -0.02 | air | stop |
| 4 | 2.319 | 1.31 | 1.58313 / 59.38 | element 2, asphere |
| 5 | -3.417 | d5 | air | asphere |
| 6 | 13.426 | 0.5 | 1.60687 / 27.03 | element 3 |
| 7 | 1.748 | d7 | air | asphere |
| 8 | -9.086 | 1.04 | 1.52542 / 55.78 | element 4 |
| 9 | -3.678 | 2.43 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.72036E-04 | 9.00099E-04 | -5.48955E-05 |
| 2 | 0 | -1.97082E-03 | 9.63123E-04 | 1.39941E-04 |
| 4 | -1.332 | -1.68761E-03 | -3.42873E-05 | -1.91821E-03 |
| 5 | 0 | 1.62582E-02 | -6.71707E-03 | -1.90345E-04 |
| 7 | -0.808 | 6.89314E-03 | 2.12931E-02 | -4.8631E-03 |
| 9 | -4.68 | -8.68046E-03 | -1.93553E-04 | 1.87597E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.235 | mm | 0.0249 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 10.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
