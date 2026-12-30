# Zoom lens, 16 elements, 20.6 to 34.24 mm, f/2.8

- lens: US5000550A/example-12
- source: US5000550A
- example: Example 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34.24
- f_number: 2.8
- half_field_deg: 46.4 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 16 elements and one aspheric surface. The focal length is 20.6 to 34.24 mm at f/2.8,
with a half field of 46.4 to 32.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.8 | 46.4 | 20.2 | 2.31 | 4.61 | 37.534422 |
| 2 | 27.37 | 2.8 | not given | 8.09 | 4.09 | 2.82 | 42.905643 |
| 3 | 34.24 | 2.8 | 32.3 | 1.04 | 5.88 | 1.03 | 48.276414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 2.1 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 21.341 | 8.8 | air |  |
| 3 | 125.838 | 4.1 | 1.63636 / 35.4 | element 2 |
| 4 | -116.274 | 2.6 | air |  |
| 5 | -62.43 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 42.18 | 3.48 | air |  |
| 7 | 48.77 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | 735.622 | d8 | air |  |
| 9 | 68.692 | 1.2 | 1.84666 / 23.9 | element 5 |
| 10 | 24.402 | 4.8 | 1.6516 / 58.5 | element 6 |
| 11 | -46.504 | 0.15 | air |  |
| 12 | 25.828 | 3.2 | 1.60311 / 60.7 | element 7 |
| 13 | 139.036 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -69.328 | 1.25 | 1.6968 / 55.5 | element 8 |
| 16 | 39.129 | 2.6 | air |  |
| 17 | -28.629 | 1 | 1.6968 / 55.5 | element 9 |
| 18 | 28.866 | 4 | 1.80518 / 25.4 | element 10 |
| 19 | -45.737 | d19 | air |  |
| 20 | 64.338 | 3.2 | 1.6516 / 58.5 | element 11 |
| 21 | -50.814 | 1.06 | 1.84666 / 23.9 | element 12 |
| 22 | -70.713 | 0.11 | air |  |
| 23 | 63.309 | 1.38 | 1.74 / 31.7 | element 13 |
| 24 | 29.923 | 2.33 | air |  |
| 25 | 367.214 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -43.677 | 0.11 | air |  |
| 27 | -163.103 | 6.35 | 1.6516 / 58.5 | element 15 |
| 28 | -16.479 | 1.48 | 1.84666 / 23.9 | element 16 |
| 29 | -43.503 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.49373E-06 | -1.18567E-09 | 1.43724E-12 | 1.33815E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 27.37 | mm | 0.109 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 34.24 | mm | 0.137 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
