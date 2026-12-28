# Zoom lens, 17 elements, 8.5 to 170 mm, f/2.7 to 4.5

- lens: US10095010B2/embodiment-2
- source: US10095010B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 170
- f_number: 2.7 to 4.5
- half_field_deg: 37.14 to 2.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 8.5 to 170 mm
at f/2.7 to 4.5, with a half field of 37.14 to 2.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.7 | 37.14 | 1.03 | 43.57 | 13.28 | 2.11 | 6.79 |
| 2 | 54.45 | 3.96 | 7.74 | 30.59 | 14.02 | 0.91 | 10.84 | 10.42 |
| 3 | 170 | 4.5 | 2.49 | 43.25 | 1.35 | 0.79 | 6.13 | 15.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 628.518 | 1.71 | 1.90366 / 31.3 | element 1 |
| 2 | 62.741 | 1 | air |  |
| 3 | 63.212 | 7.46 | 1.497 / 81.5 | element 2 |
| 4 | -170.632 | 0.15 | air |  |
| 5 | 67.586 | 4.64 | 1.53775 / 74.7 | element 3 |
| 6 | 7465.192 | 0.15 | air |  |
| 7 | 53.915 | 3.91 | 1.76385 / 48.5 | element 4 |
| 8 | 163.85 | d8 | air |  |
| 9 | 11891.795 | 0.89 | 1.85135 / 40.1 | element 5 |
| 10 | 11.946 | 7.12 | air | asphere |
| 11 | -17.253 | 0.68 | 1.59522 / 67.7 | element 6 |
| 12 | 64.849 | 0.14 | air |  |
| 13 | 42.108 | 2.71 | 1.92286 / 18.9 | element 7 |
| 14 | -89.121 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.38 | 4.8 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -71.741 | 2.38 | air | asphere |
| 18 | 69.289 | 0.89 | 1.834 / 37.2 | element 9 |
| 19 | 13.817 | 0.91 | air |  |
| 20 | 23.568 | 3.16 | 1.497 / 81.5 | element 10 |
| 21 | -95.858 | 6.51 | air |  |
| 22 | 25.709 | 3.72 | 1.59522 / 67.7 | element 11 |
| 23 | -16.166 | 0.6 | 1.69895 / 30.1 | element 12 |
| 24 | -51.871 | d24 | air |  |
| 25 | -147.095 | 2.11 | 1.95906 / 17.5 | element 13 |
| 26 | -20.213 | 0.85 | 1.834 / 37.2 | element 14 |
| 27 | 14.67 | d27 | air |  |
| 28 | 50.676 | 0.76 | 1.80809 / 22.8 | element 15 |
| 29 | 17.046 | 3.77 | 1.60342 / 38 | element 16 |
| 30 | 111.069 | 0.1 | air |  |
| 31 | 20.508 | 5.08 | 1.497 / 81.5 | element 17 |
| 32 | -34.358 | 7 | air |  |
| 33 | infinity | 2 | 1.51633 / 64.1 |  |
| 34 | infinity | 3.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | -0.527323 | 1.30485E-05 | 5.1593E-08 | 2.88029E-09 | -2.93057E-11 | 2.02915E-13 |
| 16 | -0.0818409 | -2.12687E-05 | -8.02485E-08 | 3.27136E-10 | -5.43347E-12 | -2.05658E-14 |
| 17 | -25.6428 | 9.78783E-06 | -5.78943E-08 | 8.1615E-10 | -8.99064E-12 | 6.39737E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.37 | mm | 0.0455 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.14 deg, position 1 | 6.44 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 54.45 | mm | 0.218 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.37 | mm | 0.0455 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.74 deg, position 2 | 7.4 | mm | 0.148 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 170 | mm | 0.68 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.37 | mm | 0.085 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.49 deg, position 3 | 7.4 | mm | 0.148 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.75949), `ih_2` (calculated 7.59608): the printed height
  is that without distortion.
