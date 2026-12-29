# Zoom lens, 16 elements, 1 to 9.67 mm, f/2.88 to 3.58

- lens: US6392816B1/example-3
- source: US6392816B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 2.88 to 3.58
- half_field_deg: 29.25 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system and
optical apparatus having the same". It has 16 elements and 2 aspheric surfaces. The focal length is
1 to 9.67 mm at f/2.88 to 3.58, with a half field of 29.25 to 3.3 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 29.25 | 0.13 | 4.7 | 0.38 | 1.8 | 0.4 | 0.987192 |
| 2 | 5.21 | not given | not given | 3.61 | 1.22 | 1.59 | 0.47 | 0.53 | 0.989008 |
| 3 | 9.67 | 3.58 | 3.3 | 4.59 | 0.24 | 1.2 | 1 | 0.39 | 1.000966 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.207 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 5.733 | 0.87 | 1.496999 / 81.5 | element 2 |
| 3 | -44.677 | 0.03 | air |  |
| 4 | 4.736 | 0.52 | 1.696797 / 55.5 | element 3 |
| 5 | 10.801 | d5 | air |  |
| 6 | 6.889 | 0.13 | 1.834807 / 42.7 | element 4 |
| 7 | 1.266 | 0.77 | air |  |
| 8 | -3.755 | 0.11 | 1.696797 / 55.5 | element 5 |
| 9 | -45.524 | 0.07 | air |  |
| 10 | 2.096 | 0.48 | 1.84666 / 23.8 | element 6 |
| 11 | 47.523 | 0.1 | 1.834807 / 42.7 | element 7 |
| 12 | 2.754 | d12 | air |  |
| 13 | infinity | 0.31 | air | stop |
| 14 | 7.107 | 0.29 | 1.696797 / 55.5 | element 8 |
| 15 | -4.725 | 0.11 | air |  |
| 16 | 6.416 | 0.39 | 1.603112 / 60.6 | element 9 |
| 17 | -2.146 | 0.08 | 1.84666 / 23.8 | element 10 |
| 18 | -6.123 | d18 | air |  |
| 19 | -2.655 | 0.28 | 1.688931 / 31.1 | element 11, asphere |
| 20 | -1.418 | 0.09 | 1.51633 / 64.1 | element 12 |
| 21 | 5.761 | d21 | air |  |
| 22 | 4.185 | 0.4 | 1.696797 / 55.5 | element 13 |
| 23 | -4.557 | 0.03 | air |  |
| 24 | 2.353 | 0.43 | 1.48749 / 70.2 | element 14 |
| 25 | -4.447 | 0.09 | 1.761821 / 26.5 | element 15 |
| 26 | 3.293 | 0.11 | air |  |
| 27 | -68.82 | 0.24 | 1.583126 / 59.4 | element 16 |
| 28 | -6.503 | d28 | air | asphere |
| 29 | infinity | 0.41 | 1.51633 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -1.98576 | -1.66421E-02 | 4.09421E-03 | -1.32089E-02 |
| 28 | -13.5126 | 1.25669E-02 | 2.71734E-04 | -8.627E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.21 | mm | 0.0208 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.0387 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
