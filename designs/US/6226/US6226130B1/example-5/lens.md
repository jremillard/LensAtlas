# Zoom lens, 12 elements, 1 to 16.08 mm, f/1.65 to 2.68

- lens: US6226130B1/example-5
- source: US6226130B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.08
- f_number: 1.65 to 2.68
- half_field_deg: 29.5 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 1 to 16.08 mm at f/1.65 to 2.68, with a half field of 29.5 to 2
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
| 1 | 1 | 1.65 | 29.5 | 0.16 | 7.06 | 3.63 | 0.272837 |
| 2 | 6.07 | not given | not given | 5.42 | 1.81 | 2.63 | 1.270293 |
| 3 | 16.08 | 2.68 | 2 | 6.9 | 0.33 | 3.67 | 0.225772 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.491 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.108 | 1.01 | 1.603112 / 60.7 | element 2 |
| 3 | -156.379 | 0.04 | air |  |
| 4 | 6.721 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 18.681 | d5 | air |  |
| 6 | 8.425 | 0.16 | 1.834807 / 42.7 | element 4 |
| 7 | 1.508 | 0.67 | air |  |
| 8 | -5.965 | 0.14 | 1.834807 / 42.7 | element 5 |
| 9 | 7.802 | 0.11 | air |  |
| 10 | 3.066 | 0.55 | 1.84666 / 23.8 | element 6 |
| 11 | -7.878 | 0.05 | air |  |
| 12 | -4.92 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 12.676 | d13 | air |  |
| 14 | infinity | 0.67 | air | stop |
| 15 | -3.452 | 0.18 | 1.696797 / 55.5 | element 8 |
| 16 | -16.552 | 0.28 | air |  |
| 17 | 11.329 | 0.81 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -3.55 | d18 | air |  |
| 19 | 4.725 | 0.65 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -34.15 | 0.3 | air |  |
| 21 | 13.584 | 0.18 | 1.84666 / 23.8 | element 11 |
| 22 | 3.861 | 0.78 | 1.48749 / 70.2 | element 12 |
| 23 | -5.18 | 0.35 | air |  |
| 24 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 25 | infinity | 0.71 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 |  |
| 27 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 28 | infinity | 0.42 | 1.52 / 64 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 21.8527 | -6.25263E-03 | -1.88327E-04 | -1.78777E-05 |
| 19 | 0.643103 | -4.14656E-03 | 5.29237E-05 | -2.13505E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 6.07 | mm | 0.0243 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16.08 | mm | 0.0643 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
