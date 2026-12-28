# Zoom lens, 12 elements, 12.11 to 47.24 mm, f/1.75 to 4.09

- lens: US11061203B2/example-6
- source: US11061203B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.11 to 47.24
- f_number: 1.75 to 4.09
- half_field_deg: 41.6 to 12.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 12 elements and 2 aspheric surfaces. The focal
length is 12.11 to 47.24 mm at f/1.75 to 4.09, with a half field of 41.6 to 12.82 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 12.11 | 1.75 | 41.6 | 47.41 | 2.65 | 3.73 | 7.97 |
| 2 | 23.53 | 2.69 | 24.55 | 25.32 | 11.76 | 22.08 | 2.6 |
| 3 | 47.24 | 4.09 | 12.82 | 3.22 | 39.21 | 15 | 4.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.927 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.21 | 12.74 | air |  |
| 3 | -37.896 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 756.871 | 0.7 | air |  |
| 5 | 57.38 | 2.57 | 1.89286 / 20.4 | element 3 |
| 6 | 232.102 | d6 | air |  |
| 7 | infinity | 0.92 | air | stop |
| 8 | 46.046 | 5.96 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -48.603 | 0.81 | air | asphere |
| 10 | 17.251 | 6.08 | 1.497 / 81.5 | element 5 |
| 11 | 140.072 | 1 | 1.51742 / 52.4 | element 6 |
| 12 | 15.187 | 2.83 | air |  |
| 13 | 77.238 | 0.9 | 1.90366 / 31.3 | element 7 |
| 14 | 22.829 | 5.25 | 1.497 / 81.5 | element 8 |
| 15 | -28.874 | d15 | air |  |
| 16 | -54.799 | 0.8 | 1.497 / 81.5 | element 9 |
| 17 | 43.84 | d17 | air |  |
| 18 | 23.876 | 6.95 | 1.83481 / 42.7 | element 10 |
| 19 | 191.056 | 1.2 | 1.68893 / 31.1 | element 11 |
| 20 | 17.365 | 1.62 | air |  |
| 21 | 23.626 | 6.27 | 1.497 / 81.5 | element 12 |
| 22 | -60.902 | d22 | air |  |
| 23 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 24 | infinity | 5.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -7.99083E-06 | 1.03604E-09 | 0 | 0 | 0 |
| 9 | 1.77314 | 5.12885E-06 | -1.32177E-09 | 7.51745E-11 | -4.54528E-13 | 1.11736E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.11 | mm | 0.0484 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.11 | mm | 0.0564 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 23.53 | mm | 0.0941 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.55 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.75 | mm | 0.035 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 47.24 | mm | 0.189 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.82 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.47 | mm | 0.0419 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `ih_1` (calculated 8.3171): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 9.94577): the printed image height is 10.75 mm; the traced
  chief ray reaches 9.95 because of barrel distortion.
