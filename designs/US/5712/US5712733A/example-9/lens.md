# Zoom lens, 10 elements, 1 to 16 mm, f/1.65 to 2.93

- lens: US5712733A/example-9
- source: US5712733A
- example: Example 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16
- f_number: 1.65 to 2.93
- half_field_deg: 30.25 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 16 mm at f/1.65 to 2.93, with a half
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30.25 | 0.22 | 5.78 | 2.46 | 1.885391 |
| 2 | 5.95 | not given | not given | 4.04 | 1.96 | 1.37 | 2.978401 |
| 3 | 16 | 2.93 | 2.1 | 5.12 | 0.88 | 2.68 | 1.686255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.172 | 0.31 | 1.84666 / 23.8 | element 1 |
| 2 | 5.738 | 1.2 | 1.603112 / 60.7 | element 2 |
| 3 | -70.776 | 0.05 | air |  |
| 4 | 5.01 | 0.73 | 1.712995 / 53.8 | element 3 |
| 5 | 12.4 | d5 | air |  |
| 6 | 9.837 | 0.14 | 1.772499 / 49.6 | element 4 |
| 7 | 1.206 | 0.61 | air |  |
| 8 | -2.849 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 3.164 | 0.18 | air |  |
| 10 | 2.963 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | 123.034 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 4.976 | 0.17 | 1.834 / 37.2 | element 7 |
| 14 | 3.84 | 1.07 | 1.583126 / 59.4 | element 8 |
| 15 | -9.115 | d15 | air | asphere |
| 16 | 3.596 | 0.17 | 1.84666 / 23.8 | element 9 |
| 17 | 1.899 | 0.99 | 1.603112 / 60.7 | element 10 |
| 18 | -5.573 | 0.71 | air | asphere |
| 19 | infinity | 1.03 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -2.428 | 3.873E-03 | 2.253E-04 | -2.804E-05 | -2.798E-06 |
| 18 | 6.725 | 5.997E-03 | 8.073E-04 | -7.072E-04 | 3.799E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 5.95 | mm | 0.0238 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
