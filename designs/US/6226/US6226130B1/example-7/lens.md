# Zoom lens, 12 elements, 1 to 16.1 mm, f/1.65 to 2.68

- lens: US6226130B1/example-7
- source: US6226130B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.1
- f_number: 1.65 to 2.68
- half_field_deg: 29.5 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 1 to 16.1 mm at f/1.65 to 2.68, with a half field of 29.5 to 2
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.5 | 0.17 | 7.05 | 4.07 | 0.4552271 |
| 2 | 5.99 | not given | not given | 5.42 | 1.81 | 3.07 | 1.444372 |
| 3 | 16.1 | 2.68 | 2 | 6.9 | 0.33 | 4.11 | 0.4216038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.567 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.118 | 1.01 | 1.603112 / 60.7 | element 2 |
| 3 | -125.995 | 0.01 | air |  |
| 4 | 6.654 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 18.01 | d5 | air |  |
| 6 | 8.678 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.526 | 0.64 | air |  |
| 8 | -5.907 | 0.14 | 1.834807 / 42.7 | element 5 |
| 9 | 7.868 | 0.11 | air |  |
| 10 | 3.102 | 0.55 | 1.84666 / 23.8 | element 6 |
| 11 | -6.652 | 0.04 | air |  |
| 12 | -4.703 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 13.795 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | -3.705 | 0.18 | 1.772499 / 49.6 | element 8 |
| 16 | -16.327 | 0.35 | air |  |
| 17 | 11.96 | 0.81 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -3.626 | d18 | air |  |
| 19 | 5.02 | 0.64 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -54.719 | 0.3 | air |  |
| 21 | 10.668 | 0.18 | 1.84666 / 23.8 | element 11 |
| 22 | 3.837 | 0.81 | 1.48749 / 70.2 | element 12 |
| 23 | -5.488 | 0.35 | air |  |
| 24 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 25 | infinity | 0.71 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 |  |
| 27 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 28 | infinity | 0.42 | 1.52 / 64 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 22.3235 | -5.8258E-03 | -1.05814E-04 | -1.52391E-05 |
| 19 | 0.755412 | -3.5632E-03 | 1.14992E-05 | -1.20454E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 5.99 | mm | 0.024 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.95317), `f_3`
  (calculated 15.9755). The printed spaces are rounded, and the values change quickly with them.
