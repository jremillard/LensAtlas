# Zoom lens, 15 elements, 9.76 to 170.8 mm, f/2.88 to 3.9

- lens: US9651762B2/embodiment-5
- source: US9651762B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.76 to 170.8
- f_number: 2.88 to 3.9
- half_field_deg: 36.48 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 9.76 to 170.8
mm at f/2.88 to 3.9, with a half field of 36.48 to 2.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.085 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.76 | 2.88 | 36.48 | 1.29 | 67.56 | 30.21 | 1.5 | 2 |
| 2 | 103.58 | 3.77 | 4.53 | 57.68 | 11.17 | 6.08 | 11.28 | 16.34 |
| 3 | 170.8 | 3.9 | 2.75 | 66.11 | 2.75 | 9.2 | 14.39 | 10.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.062 | 2.5 | 1.8061 / 33.3 | element 1 |
| 2 | 83.314 | 9.84 | 1.497 / 81.5 | element 2 |
| 3 | -1696.509 | 0.17 | air |  |
| 4 | 100.848 | 5.6 | 1.497 / 81.5 | element 3 |
| 5 | 444.14 | 0.17 | air |  |
| 6 | 74.037 | 6.64 | 1.59522 / 67.7 | element 4 |
| 7 | 331.537 | d7 | air |  |
| 8 | -2641.809 | 1.6 | 1.95375 / 32.3 | element 5 |
| 9 | 18.391 | 6.78 | air |  |
| 10 | -52.009 | 1 | 1.76385 / 48.5 | element 6 |
| 11 | 256.413 | 2.25 | air |  |
| 12 | -42.25 | 1 | 1.497 / 81.5 | element 7 |
| 13 | 361.017 | 0.19 | air |  |
| 14 | 59.047 | 4.32 | 1.95906 / 17.5 | element 8 |
| 15 | -146.662 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 22.118 | 5.32 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -65.869 | 8.87 | air | asphere |
| 19 | 95.356 | 0.8 | 1.8061 / 33.3 | element 10 |
| 20 | 20.322 | 0.7 | air |  |
| 21 | 28.952 | 2.99 | 1.497 / 81.5 | element 11 |
| 22 | 28.227 | d22 | air |  |
| 23 | 25.385 | 6.9 | 1.55332 / 71.7 | element 12, asphere |
| 24 | -18.924 | 0.8 | 1.8061 / 33.3 | element 13 |
| 25 | -32.25 | d25 | air |  |
| 26 | 178.621 | 0.8 | 1.497 / 81.5 | element 14 |
| 27 | 21.462 | 23.67 | air |  |
| 28 | 23.998 | 2.98 | 1.497 / 81.5 | element 15 |
| 29 | -2350.171 | 2.99 | air |  |
| 30 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | -5.92513 | 5.82057E-05 | -2.58588E-07 | 1.27662E-09 | -4.63061E-12 | 7.89558E-15 |
| 18 | 0 | 5.44832E-06 | 6.45439E-09 | -4.15673E-11 | 0 | 0 |
| 23 | 0.651718 | -1.43082E-05 | -2.07931E-08 | 7.14543E-11 | -2.32376E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 103.58 | mm | 0.414 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.33 | mm | 0.0518 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 170.8 | mm | 0.683 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.33 | mm | 0.0854 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
