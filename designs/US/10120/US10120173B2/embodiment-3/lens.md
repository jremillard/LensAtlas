# Zoom lens, 18 elements, 10.78 to 210.2 mm, f/4.12 to 4.84

- lens: US10120173B2/embodiment-3
- source: US10120173B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.78 to 210.2
- f_number: 4.12 to 4.84
- half_field_deg: 35.6 to 1.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 10.78 to 210.2
mm at f/4.12 to 4.84, with a half field of 35.6 to 1.96 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d15 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.78 | 4.12 | 35.6 | 0.93 | 9.31 | 36.57 | 1.39 | 19.47 |
| 2 | 53.6 | 4.63 | 7.62 | 25.46 | 9.29 | 12.07 | 15.45 | 5.41 |
| 3 | 210.2 | 4.84 | 1.96 | 35.97 | 8.57 | 2.27 | 13.21 | 7.65 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.498 | 2.01 | 1.834 / 37.2 | element 1 |
| 2 | 48.074 | 9.76 | 1.497 / 81.5 | element 2 |
| 3 | -275.908 | 0.17 | air |  |
| 4 | 49.204 | 6.3 | 1.53775 / 74.7 | element 3 |
| 5 | 929.826 | 0.17 | air |  |
| 6 | 43.68 | 4.4 | 1.55332 / 71.7 | element 4 |
| 7 | 127.333 | d7 | air |  |
| 8 | 232.205 | 0.82 | 2.001 / 29.1 | element 5 |
| 9 | 12.212 | 5.97 | air |  |
| 10 | -23.519 | 0.67 | 1.75501 / 51.2 | element 6, asphere |
| 11 | 43.83 | 0.6 | air | asphere |
| 12 | 37.196 | 3.52 | 1.94595 / 18 | element 7 |
| 13 | -32.398 | d13 | air |  |
| 14 | -20.077 | 0.6 | 1.7725 / 49.6 | element 8 |
| 15 | -278.037 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 12.667 | 3.45 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -366.921 | 0.81 | air | asphere |
| 19 | 18.136 | 0.83 | 1.95375 / 32.3 | element 10 |
| 20 | 11.536 | 0.43 | air |  |
| 21 | 13.559 | 3.81 | 1.43875 / 94.9 | element 11 |
| 22 | -34.811 | 0.17 | air |  |
| 23 | 35.42 | 0.63 | 1.883 / 40.8 | element 12 |
| 24 | 9.937 | 3.61 | 1.51742 / 52.4 | element 13 |
| 25 | -97.438 | d25 | air |  |
| 26 | 45.205 | 1.2 | 1.92286 / 18.9 | element 14 |
| 27 | -51.299 | 0.6 | 1.95375 / 32.3 | element 15 |
| 28 | 15.586 | d28 | air |  |
| 29 | 179.006 | 2.98 | 1.51742 / 52.4 | element 16 |
| 30 | -11.229 | 0.6 | 1.8515 / 40.8 | element 17 |
| 31 | 77.139 | 0.17 | air |  |
| 32 | 30.328 | 3.29 | 1.53172 / 48.8 | element 18 |
| 33 | -17.932 | 10.59 | air |  |
| 34 | infinity | 2 | 1.51633 / 64.1 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -1.4268 | -3.03718E-05 | 1.69961E-08 | -3.62871E-10 |
| 11 | 4.43821 | -4.70125E-05 | 1.11725E-07 | -2.43024E-10 |
| 17 | -0.679097 | 7.72525E-06 | 6.08844E-08 | 4.12175E-10 |
| 18 | -748.65 | 4.91668E-05 | -5.77852E-08 | -1.55308E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.78 | mm | 0.0431 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.91 | mm | 0.0516 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.6 deg, position 1 | 7.41 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 53.6 | mm | 0.214 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.91 | mm | 0.0516 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 210.2 | mm | 0.841 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.91 | mm | 0.105 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
