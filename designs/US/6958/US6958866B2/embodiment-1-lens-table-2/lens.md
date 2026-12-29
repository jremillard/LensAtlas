# Zoom lens, 9 elements, 38.9 to 196.13 mm, f/5.6 to 12.9

- lens: US6958866B2/embodiment-1-lens-table-2
- source: US6958866B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 196.13
- f_number: 5.6 to 12.9
- half_field_deg: 28.3 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 38.9 to 196.13 mm at f/5.6 to 12.9, with a half field of 28.3
to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 5.6 | 28.3 | 2.83 | 17.57 | 8.860794 |
| 2 | 108.38 | 10 | 11.3 | 17 | 8.38 | 45.829074 |
| 3 | 196.13 | 12.9 | 6.3 | 27.92 | 4.24 | 81.008856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.546 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -43.635 | 0.1 | air |  |
| 3 | 31.99 | 3.18 | 1.48749 / 70.2 | element 2 |
| 4 | -95.898 | d4 | air |  |
| 5 | -15.467 | 1.16 | 1.804 / 46.6 | element 3 |
| 6 | 11.478 | 2.97 | 1.84666 / 23.8 | element 4 |
| 7 | -103.478 | 0.06 | air |  |
| 8 | 56.759 | 0.8 | 1.84666 / 23.8 | element 5 |
| 9 | 11.07 | 3.77 | 1.58913 / 61.2 | element 6 |
| 10 | -19.7 | 1 | air |  |
| 11 | 85.211 | 4.5 | 1.58913 / 61.2 | element 7 |
| 12 | -21.548 | d12 | air | asphere |
| 13 | -143.713 | 3.6 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -26.872 | 2.07 | air | asphere |
| 15 | -10.674 | 1.5 | 1.72916 / 54.7 | element 9 |
| 16 | 127.604 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.207E-05 | -3.4901E-07 | 0 |
| 13 | 0 | -2.5346E-05 | -1.3073E-06 | 1.8125E-08 |
| 14 | 0 | -1.5353E-04 | -1.3955E-06 | 9.634E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.86 | mm | 0.0354 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 108.38 | mm | 0.434 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.88 | mm | 0.184 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_3 | focal length | position 3 | 196.13 | mm | 0.785 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.18 | mm | 0.325 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
