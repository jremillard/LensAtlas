# Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.12

- lens: US6392816B1/example-6
- source: US6392816B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.63
- f_number: 2.88 to 3.12
- half_field_deg: 29.6 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system and
optical apparatus having the same". It has 15 elements and 3 aspheric surfaces. The focal length is
1 to 9.63 mm at f/2.88 to 3.12, with a half field of 29.6 to 3.35 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 29.6 | 0.14 | 4.72 | 0.39 | 1.84 | 0.83798 |
| 2 | 5.21 | not given | not given | 3.62 | 1.23 | 1.6 | 0.67 | 0.799652 |
| 3 | 9.63 | 3.12 | 3.35 | 4.61 | 0.24 | 0.99 | 1.35 | 0.722561 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.577 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 5.824 | 0.88 | 1.496999 / 81.5 | element 2 |
| 3 | -40.229 | 0.03 | air |  |
| 4 | 5.091 | 0.53 | 1.696797 / 55.5 | element 3 |
| 5 | 13.913 | d5 | air |  |
| 6 | 12.196 | 0.14 | 1.834807 / 42.7 | element 4 |
| 7 | 1.351 | 0.71 | air |  |
| 8 | -4.483 | 0.11 | 1.696797 / 55.5 | element 5 |
| 9 | -45.304 | 0.07 | air |  |
| 10 | 2.021 | 0.49 | 1.84666 / 23.8 | element 6 |
| 11 | 15.081 | 0.1 | 1.834807 / 42.7 | element 7 |
| 12 | 2.51 | d12 | air |  |
| 13 | infinity | 0.31 | air | stop |
| 14 | 12.167 | 0.3 | 1.696797 / 55.5 | element 8 |
| 15 | -4.54 | 0.11 | air |  |
| 16 | 4.381 | 0.39 | 1.603112 / 60.6 | element 9, asphere |
| 17 | -2.284 | 0.08 | 1.84666 / 23.8 | element 10 |
| 18 | -6.018 | d18 | air |  |
| 19 | -3.613 | 0.27 | 1.63636 / 35.4 | element 11 |
| 20 | -1.51 | 0.12 | 1.583126 / 59.4 | element 12 |
| 21 | 6.511 | d21 | air | asphere |
| 22 | 3.442 | 0.43 | 1.6935 / 53.2 | element 13 |
| 23 | -2.546 | 0.03 | air | asphere |
| 24 | 3.19 | 0.43 | 1.48749 / 70.2 | element 14 |
| 25 | -3.189 | 0.09 | 1.761821 / 26.5 | element 15 |
| 26 | 2.753 | 0.45 | air |  |
| 27 | infinity | 0.41 | 1.51633 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 1.89132 | -2.44841E-03 | -1.1389E-03 | 0 |
| 21 | 3.90525 | 2.32979E-03 | -2.75465E-03 | 1.58455E-03 |
| 23 | -4.28855 | -2.27812E-03 | 2.85433E-03 | -1.0579E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 5.21 | mm | 0.0208 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 9.63 | mm | 0.0385 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.71981). The
  patent means something else, or the number was misread.
