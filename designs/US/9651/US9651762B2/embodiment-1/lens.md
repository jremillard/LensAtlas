# Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9

- lens: US9651762B2/embodiment-1
- source: US9651762B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.76 to 170.79
- f_number: 2.88 to 3.9
- half_field_deg: 36.48 to 2.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 3 aspheric surfaces. The focal length is 9.76 to 170.79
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
| 1 | 9.76 | 2.88 | 36.48 | 1.34 | 57.96 | 28.98 | 1.45 | 2 |
| 2 | 104 | 3.77 | 4.51 | 49.2 | 10.1 | 6.18 | 9.25 | 17 |
| 3 | 170.79 | 3.9 | 2.75 | 56.36 | 2.95 | 6.98 | 12.58 | 12.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.055 | 2.5 | 1.8061 / 33.3 | element 1 |
| 2 | 72.313 | 10.52 | 1.497 / 81.5 | element 2 |
| 3 | -2679.33 | 0.17 | air |  |
| 4 | 89.122 | 5.86 | 1.497 / 81.5 | element 3 |
| 5 | 449.444 | 0.17 | air |  |
| 6 | 67.656 | 6.68 | 1.59522 / 67.7 | element 4 |
| 7 | 356.1 | d7 | air |  |
| 8 | -2219.128 | 1.6 | 1.83481 / 42.7 | element 5 |
| 9 | 19.484 | 6.37 | air |  |
| 10 | -76.813 | 1 | 1.7725 / 49.6 | element 6 |
| 11 | 41.036 | 1.53 | air |  |
| 12 | 33.696 | 2.92 | 1.95906 / 17.5 | element 7 |
| 13 | 232.204 | 1.9 | air |  |
| 14 | -49.384 | 1 | 1.59522 / 67.7 | element 8 |
| 15 | 386.409 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 20.286 | 6.72 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -77.959 | 6.76 | air | asphere |
| 19 | 55.195 | 0.8 | 1.8061 / 33.3 | element 10 |
| 20 | 18.092 | 2.19 | air |  |
| 21 | 105.348 | 3 | 1.497 / 81.5 | element 11 |
| 22 | -2334.343 | d22 | air |  |
| 23 | 24.9 | 6.87 | 1.55332 / 71.7 | element 12, asphere |
| 24 | -22.828 | 0.8 | 1.8061 / 33.3 | element 13 |
| 25 | -40.092 | d25 | air |  |
| 26 | 3362.929 | 0.8 | 1.497 / 81.5 | element 14 |
| 27 | 19.798 | 23.65 | air |  |
| 28 | 22.187 | 3.31 | 1.497 / 81.5 | element 15 |
| 29 | -900.767 | 3 | air |  |
| 30 | infinity | 3.5 | 1.51633 / 64.1 |  |
| 31 | infinity | 2.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | -4.41539 | 5.28563E-05 | -1.89109E-07 | 7.14574E-10 | -2.37488E-12 | 2.02031E-15 |
| 18 | 0 | 4.16282E-06 | 1.03936E-08 | -1.64141E-10 | 0 | 0 |
| 23 | 0.391772 | -8.64529E-06 | -1.96615E-08 | 7.94665E-11 | -3.34431E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.76 | mm | 0.039 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.33 | mm | 0.0293 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 104 | mm | 0.416 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.33 | mm | 0.052 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 170.79 | mm | 0.683 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.33 | mm | 0.0854 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
