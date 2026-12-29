# Zoom lens, 14 elements, 1 to 11.79 mm, f/1.65 to 2.85

- lens: US6473231B2/example-9
- source: US6473231B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.79
- f_number: 1.65 to 2.85
- half_field_deg: 29.95 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 14 elements and 3 aspheric surfaces. The focal length is 1 to
11.79 mm at f/1.65 to 2.85, with a half field of 29.95 to 2.8 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.95 | 0.17 | 4.78 | 2.35 | 1.044854 |
| 2 | 5.31 | not given | not given | 3.63 | 1.33 | 1.6 | 1.786789 |
| 3 | 11.79 | 2.85 | 2.8 | 4.6 | 0.35 | 2.36 | 1.039906 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.974 | 0.33 | 1.84666 / 23.8 | element 1 |
| 2 | 5.521 | 1.32 | 1.603112 / 60.6 | element 2 |
| 3 | -369.252 | 0.04 | air |  |
| 4 | 5.752 | 0.78 | 1.696797 / 55.5 | element 3 |
| 5 | 20.226 | d5 | air |  |
| 6 | 8.4 | 0.19 | 1.882997 / 40.8 | element 4 |
| 7 | 1.587 | 0.74 | air |  |
| 8 | -3.274 | 0.14 | 1.834807 / 42.7 | element 5 |
| 9 | -37.214 | 0.11 | air |  |
| 10 | 2.691 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -5.145 | 0.05 | air |  |
| 12 | -3.416 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 3.822 | d13 | air |  |
| 14 | infinity | 0.71 | air | stop |
| 15 | -2.929 | 0.19 | 1.6779 / 55.3 | element 8, asphere |
| 16 | 17.608 | 0.49 | 1.698947 / 30.1 | element 9 |
| 17 | -6.475 | 0.24 | air |  |
| 18 | 9.699 | 0.16 | 1.84666 / 23.8 | element 10 |
| 19 | 6.493 | 0.71 | 1.58913 / 61.2 | element 11 |
| 20 | -5.919 | d20 | air | asphere |
| 21 | 4.974 | 0.64 | 1.583126 / 59.4 | element 12, asphere |
| 22 | -13.664 | 0.04 | air |  |
| 23 | 5.735 | 0.19 | 1.84666 / 23.8 | element 13 |
| 24 | 2.719 | 1.04 | 1.48749 / 70.2 | element 14 |
| 25 | -7.127 | 0.47 | air |  |
| 26 | infinity | 0.33 | 1.51633 / 64.2 |  |
| 27 | infinity | 0.33 | 1.55232 / 63.4 |  |
| 28 | infinity | 0.18 | 1.55671 / 58.6 |  |
| 29 | infinity | 3.29 | 1.58913 / 61.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0.331301 | -5.15009E-04 | 9.55288E-05 | 0 |
| 20 | 5.35769 | 4.25451E-03 | 3.9687E-04 | 1.19474E-04 |
| 21 | -0.505051 | -2.5729E-03 | 1.42977E-04 | -7.66155E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 5.31 | mm | 0.0212 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 11.79 | mm | 0.0472 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
