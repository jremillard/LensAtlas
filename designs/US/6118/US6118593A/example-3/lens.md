# Zoom lens, 12 elements, 1 to 30.04 mm, f/1.65 to 3.9

- lens: US6118593A/example-3
- source: US6118593A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 30.04
- f_number: 1.65 to 3.9
- half_field_deg: 31.5 to 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 30.04 mm at f/1.65 to
3.9, with a half field of 31.5 to 1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.5 | 0.27 | 9.78 | 4.21 | 2.218146 |
| 2 | 11.56 | not given | not given | 8.21 | 1.84 | 1.75 | 4.681269 |
| 3 | 30.04 | 3.9 | 1 | 9.73 | 0.32 | 4 | 2.431781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.113 | 0.44 | 1.84666 / 23.8 | element 1 |
| 2 | 8.814 | 1.5 | 1.622992 / 58.2 | element 2 |
| 3 | -189.638 | 0.05 | air |  |
| 4 | 9.019 | 0.82 | 1.834807 / 42.7 | element 3 |
| 5 | 24.538 | d5 | air |  |
| 6 | 4.772 | 0.2 | 1.804 / 46.6 | element 4 |
| 7 | 1.53 | 1.03 | air |  |
| 8 | -4.66 | 0.17 | 1.696797 / 55.5 | element 5 |
| 9 | 4.385 | 0.05 | air |  |
| 10 | 3.011 | 0.65 | 1.84666 / 23.8 | element 6 |
| 11 | -29.069 | 0.14 | air |  |
| 12 | -6.157 | 0.17 | 1.834 / 37.2 | element 7 |
| 13 | 41.871 | d13 | air |  |
| 14 | infinity | 0.35 | air | stop |
| 15 | 9.782 | 0.8 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.742 | 0.05 | air |  |
| 17 | 8.908 | 0.62 | 1.603112 / 60.6 | element 9 |
| 18 | -9.21 | 0.15 | air |  |
| 19 | -4.595 | 0.2 | 1.834807 / 42.7 | element 10 |
| 20 | 139.182 | d20 | air |  |
| 21 | 4.025 | 0.17 | 1.805181 / 25.4 | element 11 |
| 22 | 2.322 | 1 | 1.583126 / 59.4 | element 12 |
| 23 | -6.391 | 1.15 | air | asphere |
| 24 | infinity | 0.88 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 2.44598 | 8.69023E-04 | 1.6882E-04 | -8.16971E-06 | 2.13455E-06 |
| 23 | -6.46142 | -5.42052E-04 | 2.63913E-05 | 8.71904E-05 | -6.81494E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.56 | mm | 0.0462 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30.04 | mm | 0.12 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
