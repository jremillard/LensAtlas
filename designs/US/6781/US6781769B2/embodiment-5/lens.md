# Zoom lens, 5 elements, 28.84 to 69.84 mm

- lens: US6781769B2/embodiment-5
- source: US6781769B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 69.84
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 5
elements and 6 aspheric surfaces. The focal length is 28.84 to 69.84 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | not given | not given | 2.34 | 9.88 | 6.68977 |
| 2 | 52.89 | not given | not given | 3 | 3.78 | 28.627435 |
| 3 | 69.84 | not given | not given | 2.4 | 2 | 44.154805 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30 | 2 | 1.52542 / 55.78 | element 1, asphere |
| 2 | -26.201 | d2 | air | asphere |
| 3 | -26.692 | 2 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -50.505 | 1.32 | air | asphere |
| 5 | -392.797 | 3.28 | 1.48749 / 70.23 | element 3 |
| 6 | -9.12 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -45.826 | 2.53 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -28.055 | 4.15 | air | asphere |
| 10 | -9.18 | 1.5 | 1.72916 / 54.68 | element 5 |
| 11 | -45.984 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.9843E-04 | 8.953E-07 | -1.6704E-09 | -1.5727E-11 |
| 2 | 0 | -1.385E-04 | -2.2978E-07 | 4.8086E-09 | 4.6132E-12 |
| 3 | 10.69 | -1.882E-04 | -7.2487E-06 | 9.6896E-08 | -3.5102E-10 |
| 4 | 0 | 7.0678E-06 | -3.1958E-06 | 9.1962E-08 | 1.3813E-09 |
| 8 | 0 | 1.2288E-04 | 1.5069E-06 | -4.4586E-08 | 4.7281E-10 |
| 9 | 0 | 7.4324E-06 | 2.0529E-06 | -5.4475E-08 | 3.7668E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 52.89 | mm | 0.212 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 69.84 | mm | 0.279 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
