# Wide-angle lens, 13 elements, 20.442 mm, f/2.8

- lens: US4957355A/embodiment-1
- source: US4957355A
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.442
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 13 elements
and one aspheric surface. The focal length is 20.442 mm at f/2.8, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | infinity | 20.442 | 2.8 | 47 | 3.623 | 37.981 |
| 2 | 190.032 | not given | not given | not given | 1.252 | 40.406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.995 | 5 | 1.5186 / 70.08 | element 1 |
| 2 | 95.859 | 0.1 | air |  |
| 3 | 23.281 | 1.4 | 1.80458 / 25.49 | element 2 |
| 4 | 10.195 | 5 | air |  |
| 5 | 36.935 | 1.2 | 1.713 / 53.97 | element 3 |
| 6 | 12.047 | 3.2 | air |  |
| 7 | 146.392 | 3.2 | 1.80458 / 25.49 | element 4 |
| 8 | -56.052 | 1.3 | 1.7481 / 52.28 | element 5 |
| 9 | 10.566 | 5 | 1.6727 / 32.16 | element 6 |
| 10 | -35.743 | 0.1 | air |  |
| 11 | 39.235 | 3.3 | 1.6727 / 32.16 | element 7 |
| 12 | 597.045 | 1.5 | air |  |
| 13 | -36.762 | 3.2 | 1.58267 / 46.46 | element 8 |
| 14 | -14.665 | 2.6 | air |  |
| 15 | -32.15 | 3.5 | 1.77279 / 49.44 | element 9 |
| 16 | -10.048 | 1.1 | 1.79504 / 28.61 | element 10 |
| 17 | 52.115 | 1 | air |  |
| 18 | 59.969 | 3 | 1.5186 / 70.08 | element 11 |
| 19 | -20.708 | d19 | air |  |
| 20 | -50 | 1.2 | 1.49108 / 57.57 | element 12 |
| 21 | -50 | 1.2 | air | asphere |
| 22 | -38.396 | 4 | 1.5186 / 70.08 | element 13 |
| 23 | -17.634 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | 3.994E-05 | -4.918E-08 | 1.319E-09 | -7.495E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.442 | mm | 0.0818 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 37.981 | mm | 0.152 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 40.406 | mm | 0.162 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance at position 2: calculated from the printed image distance. The patent prints the
  spaces for a near object, but not its distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.