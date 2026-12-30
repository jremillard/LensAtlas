# Zoom lens, 14 elements, 20.61 to 38.72 mm, f/2.9

- lens: US12831103B2/table-1
- source: US12831103B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 38.72
- f_number: 2.9
- half_field_deg: 43.64 to 29.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and imaging apparatus including the
same". It has 14 elements and 5 aspheric surfaces. The focal length is 20.61 to 38.72 mm at f/2.9,
with a half field of 43.64 to 29.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d15 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 2.9 | 43.64 | 21.33 | 6.72 | 4.29 | 9.91 | 31.47675 |
| 2 | 29.26 | 2.9 | 36.48 | 7.98 | 11.43 | 12.93 | 5.21 | 36.18528 |
| 3 | 38.72 | 2.9 | 29.19 | 3.07 | 7.7 | 21.57 | 1.08 | 40.33304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.138 | 1.5 | 2.00100 / 29.1 | element 1 |
| 2 | 22.570 | 7.45 | air |  |
| 3 | 116.355 | 1.3 | 1.59282 / 68.6 | element 2 |
| 4 | 35.489 | 4.98 | air |  |
| 5 | -173.357 | 1.2 | 1.49700 / 81.5 | element 3 |
| 6 | 27.379 | 5.78 | 1.91082 / 35.2 | element 4 |
| 7 | 103.647 | d7 | air |  |
| 8 | -67.008 | 1 | 1.85478 / 24.8 | element 5 |
| 9 | 55.824 | 0.36 | air |  |
| 10 | 64.927 | 4.72 | 1.95375 / 32.3 | element 6 |
| 11 | -46.353 | d11 | air | asphere |
| 12 | 30.945 | 1 | 1.90366 / 31.3 | element 7 |
| 13 | 22.207 | 6.69 | 1.59522 / 67.7 | element 8 |
| 14 | -195.735 | 1.37 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | -31.517 | 0.8 | 1.61340 / 44.3 | element 9, asphere |
| 17 | 27.386 | 2.64 | 1.92286 / 20.9 | element 10 |
| 18 | 80.449 | d18 | air |  |
| 19 | 30.011 | 5.74 | 1.49700 / 81.5 | element 11 |
| 20 | -31.783 | 0.45 | air |  |
| 21 | 44.726 | 6.67 | 1.49700 / 81.5 | element 12 |
| 22 | -20.853 | 0.8 | 2.05090 / 26.9 | element 13 |
| 23 | -44.250 | 1.33 | air |  |
| 24 | 70.402 | 1.2 | 1.88202 / 37.2 | element 14, asphere |
| 25 | 27.013 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -2.12988E-07 | -1.38481E-09 | -2.96618E-12 | 0 | 0 |
| 14 | 0 | 2.70462E-08 | 5.91799E-10 | 6.68411E-12 | 0 | 0 |
| 16 | 0 | -6.84993E-07 | -1.21471E-08 | -2.80284E-11 | 0 | 0 |
| 24 | 0 | -3.85359E-05 | 1.24853E-07 | -2.07298E-10 | 0 | 0 |
| 25 | -9.43177 | 3.6216E-05 | -1.1477E-07 | 1.047E-09 | -3.4597E-12 | 2.70504E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 29.26 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 38.72 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
