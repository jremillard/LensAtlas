# Zoom lens, 5 elements, 28.84 to 87.3 mm

- lens: US6781769B2/embodiment-6
- source: US6781769B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 87.3
- f_number: not given
- half_field_deg: 2.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 5
elements and 4 aspheric surfaces. The focal length is 28.84 to 87.3 mm, with a half field of 2.69
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | not given | 2.69 | 3.5 | 17.52 | 6.592719 |
| 2 | 50.2 | not given | not given | 4 | 12.62 | 24.47913 |
| 3 | 87.3 | not given | not given | 3.2 | 9.8 | 55.680111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34 | 2 | 1.52542 / 55.78 | element 1 |
| 2 | -30.62 | d2 | air | asphere |
| 3 | -9.623 | 2.15 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -11.862 | 0.2 | air | asphere |
| 5 | 50 | 3.54 | 1.51633 / 64.14 | element 3 |
| 6 | -8.528 | 4.92 | 1.84666 / 23.78 | element 4 |
| 7 | -11.54 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -12.113 | 1.5 | 1.7725 / 49.6 | element 5, asphere |
| 10 | -209.477 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.1635 | 8.3155E-05 | -1.3862E-06 | 1.6141E-08 | -1.1822E-10 |
| 3 | 0.272 | 4.1278E-04 | -7.6374E-06 | 2.7053E-07 | -2.1736E-09 |
| 4 | 0.0981 | 3.5805E-04 | -6.1935E-06 | 2.6584E-07 | -1.8535E-09 |
| 9 | 0 | 5.9794E-05 | -6.2449E-08 | 1.9474E-09 | 2.4477E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50.2 | mm | 0.201 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
