# Zoom lens, 9 elements, 1 to 3 mm, f/2.77 to 4.9

- lens: US6844986B2/embodiment-2
- source: US6844986B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.77 to 4.9
- half_field_deg: 26.2 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus using
the same". It has 9 elements and one aspheric surface. The focal length is 1 to 3 mm at f/2.77 to
4.9, with a half field of 26.2 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.77 | 26.2 | 2.48 | 0.64 | 0.67 | 0.194179 |
| 2 | 2.17 | not given | not given | 0.85 | 2.19 | 0.44 | 0.203852 |
| 3 | 3 | 4.9 | 9.3 | 0.37 | 2.99 | 0.53 | 0.21095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.174 | 0.34 | 1.696797 / 55.5 | element 1 |
| 2 | -27.819 | 0.03 | air |  |
| 3 | 2.44 | 0.12 | 1.712995 / 53.9 | element 2 |
| 4 | 1.45 | 0.41 | air |  |
| 5 | -3.954 | 0.12 | 1.743997 / 44.8 | element 3 |
| 6 | 1.198 | 0.22 | air |  |
| 7 | 1.39 | 0.27 | 1.84666 / 23.9 | element 4 |
| 8 | 2.677 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 0.69 | 0.31 | 1.7433 / 49.3 | element 5, asphere |
| 11 | 1.62 | 0.07 | 1.805181 / 25.4 | element 6 |
| 12 | 0.634 | 0.12 | air |  |
| 13 | 2.777 | 0.21 | 1.772499 / 49.6 | element 7 |
| 14 | -3.05 | d14 | air |  |
| 15 | 8.577 | 0.07 | 1.761821 / 26.5 | element 8 |
| 16 | 2.619 | 0.25 | 1.719995 / 50.2 | element 9 |
| 17 | -4.376 | d17 | air |  |
| 18 | infinity | 0.45 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.137419 | -1.93961E-01 | -3.35111E-01 | -1.88952E-01 | -3.10932E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 2.17 | mm | 0.00868 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
