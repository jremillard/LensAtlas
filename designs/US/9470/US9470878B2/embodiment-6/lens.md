# Zoom lens, 12 elements, 4.7 to 87.77 mm, f/3.53 to 7.1

- lens: US9470878B2/embodiment-6
- source: US9470878B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 87.77
- f_number: 3.53 to 7.1
- half_field_deg: 35.03 to 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.7 to 87.77 mm at f/3.53
to 7.1, with a half field of 35.03 to 2.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.53 | 35.03 | 0.93 | 16.88 | 8.71 | 1.35 |
| 2 | 51.01 | 4.73 | 4.34 | 21.74 | 1.43 | 10.88 | 7.1 |
| 3 | 87.77 | 7.1 | 2.48 | 22.36 | 0.43 | 24.61 | 1.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.703 | 0.82 | 1.85478 / 24.8 | element 1 |
| 2 | 24.829 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | 3256.582 | 0.05 | air |  |
| 4 | 24.063 | 2.9 | 1.7725 / 49.6 | element 3 |
| 5 | 100.673 | d5 | air |  |
| 6 | 399.368 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.096 | 2.9 | air | asphere |
| 8 | -16.292 | 0.3 | 1.804 / 46.6 | element 5 |
| 9 | infinity | 0.2 | air |  |
| 10 | 17.024 | 0.3 | 1.804 / 46.6 | element 6 |
| 11 | 8.821 | 0.17 | air |  |
| 12 | 8.485 | 1.4 | 1.95906 / 17.5 | element 7 |
| 13 | 21.596 | d13 | air |  |
| 14 | infinity | -0.2 | air | stop |
| 15 | 6.582 | 1.6 | 1.76802 / 49.2 | element 8, asphere |
| 16 | -28.693 | 0.05 | air | asphere |
| 17 | 6.2 | 1.4 | 1.713 / 53.9 | element 9 |
| 18 | 18.07 | 0.3 | 2.00069 / 25.5 | element 10 |
| 19 | 4.133 | d19 | air |  |
| 20 | 12.479 | 2.6 | 1.63854 / 55.4 | element 11 |
| 21 | -11.039 | 0.4 | 1.85026 / 32.3 | element 12 |
| 22 | -55.083 | d22 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 4741.45 | -4.72041E-05 | 5.42535E-06 | -6.94159E-08 | -9.97289E-10 |
| 7 | 0.229998 | -1.12692E-04 | -4.94748E-07 | 1.37221E-06 | -2.97801E-08 |
| 15 | -0.34509 | -2.01393E-04 | 1.58506E-05 | -1.9214E-07 | 8.4703E-08 |
| 16 | -15.1399 | 1.4404E-04 | 3.12039E-05 | -2.25001E-06 | 2.17456E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.65 | mm | 0.0106 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 51.01 | mm | 0.204 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 87.77 | mm | 0.351 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.91 | mm | 0.0439 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
