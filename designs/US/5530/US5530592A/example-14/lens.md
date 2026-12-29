# Zoom lens, 12 elements, 1 to 10 mm, f/1.65

- lens: US5530592A/example-14
- source: US5530592A
- example: Example 14, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65
- half_field_deg: 30 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and one aspheric surface. The focal length is 1 to 10 mm at f/1.65, with a half field of 30
to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30 | 0.22 | 5.22 | 3.89 | 0.77 | 0.788759 |
| 2 | 3.39 | 1.65 | not given | 3.17 | 2.03 | 2.73 | 2.16 | 0.789844 |
| 3 | 10 | 1.65 | 3.3 | 5.14 | 0.29 | 3.89 | 0.77 | 0.794983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.764 | 0.365 | 1.80518 / 25.4 | element 1 |
| 2 | 6.729 | 1.5 | 1.60311 / 60.7 | element 2 |
| 3 | -27.65 | 0.038 | air |  |
| 4 | 6.196 | 0.73 | 1.713 / 53.8 | element 3 |
| 5 | 18.529 | d5 | air |  |
| 6 | 8.884 | 0.173 | 1.883 / 40.8 | element 4 |
| 7 | 1.979 | 0.923 | air |  |
| 8 | -2.438 | 0.173 | 1.6968 / 55.5 | element 5 |
| 9 | 2.653 | 0.576 | 1.84666 / 23.8 | element 6 |
| 10 | -22.105 | d10 | air |  |
| 11 | 100.867 | 0.134 | 1.60311 / 60.7 | element 7 |
| 12 | 2.619 | 0.769 | air |  |
| 13 | infinity | 0.288 | air | stop |
| 14 | 5.736 | 0.769 | 1.60342 / 38 | element 8, asphere |
| 15 | -7.212 | d15 | air |  |
| 16 | 14.834 | 0.653 | 1.51633 / 64.2 | element 9 |
| 17 | -7.247 | 0.028 | air |  |
| 18 | 8.312 | 0.173 | 1.80518 / 25.4 | element 10 |
| 19 | 3.021 | 1.153 | 1.48749 / 70.2 | element 11 |
| 20 | -6.831 | d20 | air |  |
| 21 | 4.127 | 0.5 | 1.48749 / 70.2 | element 12 |
| 22 | 8.802 | 0.769 | air |  |
| 23 | infinity | 0.48 | 1.51633 / 64.2 |  |
| 24 | infinity | 3.846 | 1.60342 / 38 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.06822 | 1.348E-04 | 1.975E-05 | 7.452E-05 | -4.393E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 3.39 | mm | 0.0136 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
