# Zoom lens, 12 elements, 4.96 to 68.6 mm, f/3.36 to 6.09

- lens: US8314996B2/embodiment-3
- source: US8314996B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.96 to 68.6
- f_number: 3.36 to 6.09
- half_field_deg: 33.88 to 3.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 4.96 to 68.6 mm
at f/3.36 to 6.09, with a half field of 33.88 to 3.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.96 | 3.36 | 33.88 | 0.8 | 16.55 | 1.9 | 2.57 | 5.06 |
| 2 | 16.36 | 4.65 | 13.33 | 10.94 | 4.87 | 1.84 | 4.15 | 11.93 |
| 3 | 68.6 | 6.09 | 3.23 | 25.72 | 0.47 | 2.5 | 18.26 | 5.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.369 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 27.571 | 2.5 | 1.43875 / 94.9 | element 2 |
| 3 | 559.981 | 0.2 | air |  |
| 4 | 30.024 | 1.95 | 1.7725 / 49.6 | element 3 |
| 5 | 181.678 | d5 | air |  |
| 6 | 1208.784 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.93 | 2.52 | air | asphere |
| 8 | -37.45 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 24.691 | 0.2 | air |  |
| 10 | 10.171 | 1 | 2.15 / 15 | element 6 |
| 11 | 18.413 | d11 | air |  |
| 12 | 7.811 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -47.243 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 14.957 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.736 | 0.51 | air |  |
| 17 | 30.949 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -9.935 | d18 | air |  |
| 19 | -22.814 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 27.914 | d20 | air |  |
| 21 | 14.636 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -213.155 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | 80.738 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.06717 | 6.59232E-04 | 1.99244E-05 | -6.18757E-07 | 2.60294E-08 |
| 12 | -1.58528 | 6.04929E-05 | 3.14605E-06 | 4.09286E-06 | -3.60415E-07 |
| 13 | -145.184 | -4.52161E-05 | 1.30432E-05 | 3.34384E-06 | -3.15471E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.96 | mm | 0.0198 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.88 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 16.36 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.36 | mm | 0.0534 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.33 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 68.6 | mm | 0.274 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.17 | mm | 0.0343 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.23 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.92063): the printed height is that without distortion.
