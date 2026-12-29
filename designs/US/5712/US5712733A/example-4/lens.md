# Zoom lens, 10 elements, 1 to 16.04 mm, f/1.65 to 2.99

- lens: US5712733A/example-4
- source: US5712733A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.04
- f_number: 1.65 to 2.99
- half_field_deg: 30.25 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 16.04 mm at f/1.65 to 2.99, with a half
field of 30.25 to 2.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30.25 | 0.23 | 5.5 | 2.88 | 1.430377 |
| 2 | 6.33 | not given | not given | 4.29 | 1.44 | 1.12 | 3.197213 |
| 3 | 16.04 | 2.99 | 2.1 | 5.44 | 0.3 | 2 | 2.30937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.478 | 0.31 | 1.84666 / 23.8 | element 1 |
| 2 | 6.369 | 1.26 | 1.603112 / 60.7 | element 2 |
| 3 | -42.192 | 0.05 | air |  |
| 4 | 5.185 | 0.69 | 1.712995 / 53.8 | element 3 |
| 5 | 11.507 | d5 | air |  |
| 6 | 9.062 | 0.14 | 1.804 / 46.6 | element 4 |
| 7 | 1.286 | 0.57 | air |  |
| 8 | -2.64 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 2.64 | 0.18 | air |  |
| 10 | 2.873 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | 78.984 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 4.324 | 1.1 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -3.501 | 0.04 | air |  |
| 15 | -3.84 | 0.19 | 1.834 / 37.2 | element 8 |
| 16 | -7.448 | d16 | air |  |
| 17 | 2.961 | 0.17 | 1.84666 / 23.8 | element 9 |
| 18 | 1.708 | 0.03 | air |  |
| 19 | 1.792 | 1.05 | 1.583126 / 59.4 | element 10 |
| 20 | -6.836 | 0.71 | air | asphere |
| 21 | infinity | 1.03 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 1.586 | -7.12E-03 | -5.89E-04 |
| 20 | 19.2 | 8.813E-03 | -5.197E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 6.33 | mm | 0.0253 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.04 | mm | 0.0642 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
