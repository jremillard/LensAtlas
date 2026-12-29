# Zoom lens, 12 elements, 77.25 to 289.96 mm, f/4.6 to 6.2

- lens: US6778331B2/embodiment-1-lens-table-3
- source: US6778331B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 289.96
- f_number: 4.6 to 6.2
- half_field_deg: 16 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 12 elements and one
aspheric surface. The focal length is 77.25 to 289.96 mm at f/4.6 to 6.2, with a half field of 16 to
4.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d22 |
|---|---|---|---|---|---|---|
| 1 | 77.25 | 4.6 | 16 | 2.09 | 29.65 | 58.975059 |
| 2 | 200.01 | 5.4 | 6 | 41.03 | 11.18 | 73.172528 |
| 3 | 289.96 | 6.2 | 4.2 | 47.23 | 2.5 | 87.563777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.154 | 5.84 | 1.51633 / 64.1 | element 1 |
| 2 | 849.794 | 0.1 | air |  |
| 3 | 90.032 | 1.6 | 1.80518 / 25.4 | element 2 |
| 4 | 54.587 | 1.26 | air |  |
| 5 | 66.472 | 6.32 | 1.51633 / 64.1 | element 3 |
| 6 | 14468.316 | d6 | air |  |
| 7 | -358.787 | 1.2 | 1.734 / 51.5 | element 4 |
| 8 | 19.072 | 4.78 | 1.80518 / 25.4 | element 5 |
| 9 | 56.616 | 2.77 | air |  |
| 10 | -53.066 | 1 | 1.8061 / 40.9 | element 6 |
| 11 | 203.804 | d11 | air |  |
| 12 | 40.67 | 4.52 | 1.51633 / 64.1 | element 7 |
| 13 | -101.825 | 0.1 | air |  |
| 14 | 24.587 | 5.64 | 1.48749 / 70.2 | element 8 |
| 15 | -207.47 | 1.1 | 1.80518 / 25.4 | element 9 |
| 16 | 47.627 | 1.34 | air |  |
| 17 | 53.671 | 2 | 1.52538 / 56.3 | element 10 |
| 18 | 62.57 | 20.5 | air | asphere |
| 19 | 45.515 | 3.34 | 1.64769 / 33.8 | element 11 |
| 20 | -45.515 | 4.19 | air |  |
| 21 | -24.623 | 1.1 | 1.804 / 46.6 | element 12 |
| 22 | 198.202 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0 | 7.089E-06 | -1.8612E-09 | 1.423E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.25 | mm | 0.309 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58.97 | mm | 0.236 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 200.01 | mm | 0.8 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.19 | mm | 0.293 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 289.96 | mm | 1.16 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 87.56 | mm | 0.35 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
