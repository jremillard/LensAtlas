# Zoom lens, 9 elements, 1 to 11.97 mm, f/2.05 to 2.56

- lens: US6049431A/example-5
- source: US6049431A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.97
- f_number: 2.05 to 2.56
- half_field_deg: 36.6 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 11.97 mm at f/2.05 to 2.56, with a half field of 36.6 to 3.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 36.6 | 0.19 | 5.14 | 2.38 | 1.051591 |
| 2 | 5.49 | not given | not given | 3.97 | 1.36 | 0.81 | 2.618956 |
| 3 | 11.97 | 2.56 | 3.55 | 5.03 | 0.3 | 1.18 | 2.25135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.414 | 0.42 | 1.922862 / 20.9 | element 1 |
| 2 | 7.987 | 1.53 | air |  |
| 3 | 10.014 | 1.48 | 1.603112 / 60.7 | element 2 |
| 4 | -20.175 | 0.06 | air |  |
| 5 | 5.394 | 0.76 | 1.696797 / 55.5 | element 3 |
| 6 | 13.464 | d6 | air |  |
| 7 | 18.014 | 0.18 | 1.882997 / 40.8 | element 4 |
| 8 | 1.872 | 0.68 | air |  |
| 9 | -2.487 | 0.18 | 1.696797 / 55.5 | element 5 |
| 10 | 3.299 | 0.27 | air |  |
| 11 | 3.871 | 0.39 | 1.84666 / 23.8 | element 6 |
| 12 | 55.825 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 3.495 | 0.67 | 1.583126 / 59.4 | element 7, asphere |
| 15 | -16.835 | d15 | air |  |
| 16 | 3.411 | 0.21 | 1.84666 / 23.8 | element 8 |
| 17 | 1.602 | 0.05 | air |  |
| 18 | 1.738 | 0.94 | 1.583126 / 59.4 | element 9 |
| 19 | -4.216 | 1.21 | air | asphere |
| 20 | infinity | 1.17 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.979 | -1.431E-04 | -8.619E-05 | -2.057E-04 | 5.746E-05 |
| 19 | -4.936 | -8.851E-03 | -1.521E-03 | -2.223E-03 | -5.09E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 5.49 | mm | 0.022 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 11.97 | mm | 0.0479 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
