# Zoom lens, 6 elements, 5.23 to 11.49 mm, f/2.7 to 4

- lens: US6943962B2/example-2
- source: US6943962B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.23 to 11.49
- f_number: 2.7 to 4
- half_field_deg: 32.05 to 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 5.23 to 11.49 mm at f/2.7 to 4, with a half field of 32.05 to
15.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.23 | 2.7 | 32.05 | 9.35 | 2.07 | 3.27 | 0.9991747 |
| 2 | 8.15 | not given | not given | 4.51 | 6.69 | 1.84 | 0.9992061 |
| 3 | 11.49 | 4 | 15.9 | 1.69 | 10.24 | 1.48 | 1.006293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.604 | 1.2 | 1.6935 / 53.2 | element 1 |
| 2 | 3.586 | 1.54 | air | asphere |
| 3 | 5.99 | 2 | 1.76182 / 26.5 | element 2 |
| 4 | 11.113 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 3.336 | 2 | 1.58913 / 61.3 | element 3, asphere |
| 7 | 7.475 | 0.5 | 1.76182 / 26.5 | element 4 |
| 8 | 3.165 | 0.55 | air |  |
| 9 | 6.999 | 1.6 | 1.60311 / 60.6 | element 5 |
| 10 | -11.947 | d10 | air |  |
| 11 | 20.535 | 1.5 | 1.48749 / 70.2 | element 6 |
| 12 | -125.155 | d12 | air |  |
| 13 | infinity | 2.7 | 1.51633 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.823542 | 6.58857E-04 | 2.14593E-05 | 7.90153E-08 |
| 6 | -0.348751 | -3.90199E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.23 | mm | 0.0209 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.15 | mm | 0.0326 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 11.49 | mm | 0.046 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
