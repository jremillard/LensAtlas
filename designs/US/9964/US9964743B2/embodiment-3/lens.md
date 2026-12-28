# Zoom lens, 14 elements, 3.6 to 9.28 mm, f/1.8 to 2.5

- lens: US9964743B2/embodiment-3
- source: US9964743B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.6 to 9.28
- f_number: 1.8 to 2.5
- half_field_deg: 39.8 to 17.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 3.6 to 9.28 mm
at f/1.8 to 2.5, with a half field of 39.8 to 17.92 degrees. The table gives 4 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 1.8 | 39.8 | 0.6 | 48.76 | 12.13 | 4.03 |
| 2 | 40.18 | 3.5 | 4.27 | 31.79 | 10.04 | 5.22 | 18.47 |
| 3 | 180 | 5.6 | 0.95 | 39.59 | 1.77 | 22.13 | 2.03 |
| 4 | 9.28 | 2.5 | 17.92 | 14.25 | 27.13 | 15.89 | 8.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.615 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 43.505 | 6.69 | 1.497 / 81.5 | element 2 |
| 3 | 350.006 | 0.15 | air |  |
| 4 | 47.844 | 3.39 | 1.59522 / 67.7 | element 3 |
| 5 | 126.104 | 0.1 | air |  |
| 6 | 40.721 | 3.08 | 1.59522 / 67.7 | element 4 |
| 7 | 95.108 | d7 | air |  |
| 8 | 45.836 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.2 | 4.97 | air |  |
| 10 | -32.239 | 0.4 | 1.91082 / 35.3 | element 6 |
| 11 | 24.28 | 0.12 | air |  |
| 12 | 14.516 | 3.66 | 1.95906 / 17.5 | element 7 |
| 13 | -21.812 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 60.799 | d14 | air |  |
| 15 | infinity | 0.34 | air | stop |
| 16 | 12.896 | 3.5 | 1.58313 / 59.4 | element 9, asphere |
| 17 | 62.566 | 0.1 | air | asphere |
| 18 | 19.668 | 1.68 | 1.72916 / 54.7 | element 10 |
| 19 | 46.477 | 1 | air |  |
| 20 | 17.142 | 0.55 | 1.84666 / 23.8 | element 11 |
| 21 | 9.45 | 2.84 | air |  |
| 22 | 20.277 | 2 | 1.48749 / 70.2 | element 12 |
| 23 | 195.097 | d23 | air |  |
| 24 | 18.649 | 2.2 | 1.55332 / 71.7 | element 13, asphere |
| 25 | -23.644 | 0.5 | 1.85478 / 24.8 | element 14 |
| 26 | -53.634 | d26 | air |  |
| 27 | infinity | 1.44 | 1.515 / 70 |  |
| 28 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.267885 | 3.1381E-06 | -1.61502E-07 | -1.78081E-09 |
| 17 | -1.97044 | 4.3715E-05 | -3.95984E-07 | 0 |
| 24 | -2.24477 | 3.33214E-05 | -4.39373E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.78 | mm | 0.0351 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 40.18 | mm | 0.161 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 23.22 | mm | 0.0929 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.27 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 180 | mm | 0.72 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.78 | mm | 0.09 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 0.95 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 9.28 | mm | 0.0371 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 13.01 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 17.92 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.82142): the printed height is that without distortion.
