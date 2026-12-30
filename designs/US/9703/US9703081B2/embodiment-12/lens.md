# Zoom projection lens, 15 elements, 13 to 19.6 mm, f/2.56 to 3.34

- lens: US9703081B2/embodiment-12
- source: US9703081B2
- example: Embodiment 12, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.56 to 3.34
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by RICOH COMPANY, LTD. from the patent "Projection zoom lens and projector".
It has 15 elements and 3 aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.56 to 3.34,
with a half field of 42.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1600 from surface 1.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.56 | 42.1 | 7.4 | 10.36 | 8.16 | 1.17 | 0.3 | 32.709518 |
| 2 | 19.6 | 3.34 | not given | 9.85 | 0.88 | 1.3 | 2.51 | 4.11 | 41.360164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.449 | 2.3 | 1.834 / 37.35 | element 1 |
| 2 | 26.427 | 6.56 | air |  |
| 3 | -53.376 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -109.653 | 4.05 | air | asphere |
| 5 | 92.643 | 2 | 1.84066 / 23.78 | element 3 |
| 6 | 28.233 | d6 | air |  |
| 7 | 52.587 | 7.13 | 1.74077 / 27.79 | element 4 |
| 8 | -49.285 | 0.3 | air |  |
| 9 | -115.143 | 1.5 | 1.497 / 81.55 | element 5 |
| 10 | 18.863 | 6.63 | air |  |
| 11 | -51.003 | 5.78 | 1.64769 / 33.79 | element 6 |
| 12 | -17.507 | 1.8 | 1.7725 / 49.6 | element 7 |
| 13 | -115.408 | d13 | air |  |
| 14 | 163.737 | 5.96 | 1.72 / 45.02 | element 8 |
| 15 | -100.84 | d15 | air |  |
| 16 | 30.237 | 3.55 | 1.6935 / 53.21 | element 9 |
| 17 | 79.627 | 11.09 | air |  |
| 18 | 19.188 | 4.45 | 1.497 / 81.55 | element 10 |
| 19 | -115.974 | 0.36 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 939.962 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 11.33 | 4.78 | 1.48749 / 70.44 | element 12 |
| 23 | -102.568 | 2.71 | air |  |
| 24 | -14.396 | 1.6 | 1.8061 / 40.93 | element 13 |
| 25 | -21.083 | 0.3 | air |  |
| 26 | 150.443 | 4.13 | 1.48749 / 70.44 | element 14 |
| 27 | -20.138 | d27 | air |  |
| 28 | -42.06487 | 2.1 | 1.5168 / 64.17 | element 15, asphere |
| 29 | -38.38528 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.2637E-05 | -1.7443E-07 | 2.6784E-10 | -4.4343E-14 | -4.7993E-16 | 8.2672E-19 | -5.3601E-22 |
| 4 | 0 | 7.7646E-05 | -8.9716E-08 | -1.6957E-10 | 7.8428E-13 | 9.5429E-16 | -6.3341E-18 | 6.0698E-21 |
| 28 | 0 | -8.2792E-06 | -3.5642E-08 | 5.8201E-10 | -7.3678E-13 | -4.7993E-16 | 8.2672E-19 | -5.3601E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints the spaces of an intermediate position, without its focal length: d6 9.78,
  d13 3.94, d15 5.34, d20 1.76, d27 2.97.
- Asphere: the formula of the patent has 1 - k (H/R)², and the table prints K = 0. Read as the usual
  conic constant 0 the image is sharp, with a paraboloid it is not, so K is 0.
