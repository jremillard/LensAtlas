# Zoom lens, 8 elements, 1 to 3 mm, f/3.23 to 5.6

- lens: US6844986B2/embodiment-4
- source: US6844986B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 3.23 to 5.6
- half_field_deg: 30.95 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus using
the same". It has 8 elements and one aspheric surface. The focal length is 1 to 3 mm at f/3.23 to
5.6, with a half field of 30.95 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.23 | 30.95 | 3.06 | 0.74 | 0.8 | 0.21438 |
| 2 | 1.98 | not given | not given | 1.19 | 2.25 | 0.61 | 0.217063 |
| 3 | 3 | 5.6 | 11.3 | 0.4 | 3.4 | 0.78 | 0.213925 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.353 | 0.15 | 1.48749 / 70.2 | element 1 |
| 2 | 1.953 | 0.49 | air |  |
| 3 | -3.809 | 0.15 | 1.51633 / 64.1 | element 2 |
| 4 | 2.862 | 0.28 | air |  |
| 5 | 2.969 | 0.33 | 1.84666 / 23.9 | element 3 |
| 6 | 5.113 | d6 | air |  |
| 7 | infinity | 0.13 | air | stop |
| 8 | 0.855 | 0.4 | 1.7433 / 49.3 | element 4, asphere |
| 9 | 1.879 | 0.09 | 1.805181 / 25.4 | element 5 |
| 10 | 0.772 | 0.14 | air |  |
| 11 | 2.655 | 0.25 | 1.772499 / 49.6 | element 6 |
| 12 | -4.791 | d12 | air |  |
| 13 | 15.428 | 0.3 | 1.696797 / 55.5 | element 7 |
| 14 | -2.134 | 0.09 | 1.805181 / 25.4 | element 8 |
| 15 | -3.823 | d15 | air |  |
| 16 | infinity | 0.55 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.171792 | -1.0382E-01 | -1.10914E-01 | -1.70712E-01 | -1.19265E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1.98 | mm | 0.00792 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
