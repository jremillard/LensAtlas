# Zoom lens, 18 elements, 29 to 290 mm, f/3.5 to 6.2

- lens: US6690519B2/embodiment-5
- source: US6690519B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290
- f_number: 3.5 to 6.2
- half_field_deg: 38 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 18
elements and 2 aspheric surfaces. The focal length is 29 to 290 mm at f/3.5 to 6.2, with a half
field of 38 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d23 | d26 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38 | 2.11 | 27.61 | 2.96 | 9.53 | 39.084838 |
| 2 | 85.01 | 5.4 | 13.8 | 30.89 | 13.37 | 4.12 | 2.9 | 75.642792 |
| 3 | 290 | 6.2 | 4.1 | 69.54 | 2 | 4.28 | 1.25 | 90.672689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.961 | 1.85 | 1.80518 / 25.4 | element 1 |
| 2 | 62.29 | 0.74 | air |  |
| 3 | 64.574 | 7.37 | 1.497 / 81.6 | element 2 |
| 4 | 259.015 | 0.2 | air |  |
| 5 | 76.364 | 6.9 | 1.60311 / 60.7 | element 3 |
| 6 | 690.057 | d6 | air |  |
| 7 | 252.543 | 0.12 | 1.527 | element 4, asphere |
| 8 | 162 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 18.83 | 6.47 | air |  |
| 10 | -48.908 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 65.265 | 0.1 | air |  |
| 12 | 36.636 | 5.52 | 1.84666 / 23.8 | element 7 |
| 13 | -40.799 | 1.22 | air |  |
| 14 | -25.965 | 0.9 | 1.816 / 46.6 | element 8 |
| 15 | -214.548 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 24.338 | 5.16 | 1.497 / 81.6 | element 9 |
| 18 | -84.572 | 0.62 | air |  |
| 19 | 54.199 | 2.64 | 1.713 / 53.9 | element 10 |
| 20 | -377.41 | 0.1 | air |  |
| 21 | 36.643 | 4.67 | 1.48749 / 70.2 | element 11 |
| 22 | -32.804 | 0.9 | 1.80518 / 25.4 | element 12 |
| 23 | 95.185 | d23 | air |  |
| 24 | -33.042 | 2.8 | 1.80518 / 25.4 | element 13 |
| 25 | -17.653 | 0.9 | 1.804 / 46.6 | element 14 |
| 26 | -106.916 | d26 | air |  |
| 27 | 37.654 | 3.4 | 1.51633 / 64.1 | element 15 |
| 28 | -89.322 | 0.1 | air |  |
| 29 | 228.826 | 2.6 | 1.58144 / 40.7 | element 16 |
| 30 | -55.281 | 0.97 | air |  |
| 31 | -93.328 | 0.35 | 1.527 / 43.7 | element 17, asphere |
| 32 | -41.572 | 0.9 | 1.83481 / 42.7 | element 18 |
| 33 | 58.361 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.3779E-06 | -1.2115E-08 | 4.0615E-11 | 0 |
| 31 | 0 | -4.2226E-05 | 1.5022E-08 | -7.3053E-10 | 3.4799E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.08 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 85.01 | mm | 0.34 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 75.61 | mm | 0.302 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.63 | mm | 0.363 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.5 mm in front of surface 16 of the patent. It has its own row here,
  surface 16, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d15, is 0.5 mm shorter than printed.
