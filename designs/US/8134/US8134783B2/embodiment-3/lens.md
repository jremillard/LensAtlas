# Zoom lens, 11 elements, 6.44 to 74.41 mm, f/2 to 3.5

- lens: US8134783B2/embodiment-3
- source: US8134783B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 74.41
- f_number: 2 to 3.5
- half_field_deg: 29.2 to 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and one aspheric surface. The focal length is
6.44 to 74.41 mm at f/2 to 3.5, with a half field of 29.2 to 2.77 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.44 | 2 | 29.2 | 0.8 | 24.77 | 9.2 | 1.16 | 1.81 | 10.1 |
| 2 | 20.06 | 2.9 | 10.18 | 15 | 8.56 | 6.53 | 2.46 | 2.74 | 13.25 |
| 3 | 74.41 | 3.5 | 2.77 | 26.46 | 3 | 1.45 | 4.31 | 9.36 | 6.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.395 | 1.5 | 2.105 / 17.2 | element 1 |
| 2 | 43.93 | 4.82 | 1.497 / 81.5 | element 2 |
| 3 | -104.107 | 0.2 | air |  |
| 4 | 29.151 | 2.79 | 1.83481 / 42.7 | element 3 |
| 5 | 56.294 | d5 | air |  |
| 6 | 41.126 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 12.363 | 4.73 | air |  |
| 8 | -21.945 | 0.75 | 1.60311 / 60.6 | element 5 |
| 9 | 12.475 | 1.65 | air |  |
| 10 | 15.369 | 1.69 | 1.92286 / 18.9 | element 6 |
| 11 | 31.922 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.798 | 3.34 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 81.572 | 3.98 | air |  |
| 15 | 15.028 | 0.7 | 2.105 / 17.2 | element 8 |
| 16 | 8.998 | 1.09 | air |  |
| 17 | 78.174 | 1.35 | 1.84666 / 23.8 | element 9 |
| 18 | -100.308 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 15.407 | 0.8 | 1.84666 / 23.8 | element 10 |
| 21 | 9.67 | 2.76 | 1.804 / 46.6 | element 11 |
| 22 | 671.415 | d22 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1.04021 | -8.59213E-05 | 1.85956E-04 | -1.01902E-04 | 3.69765E-05 | -6.93498E-06 | 5.71959E-07 | -1.88292E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.26 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.2 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20.06 | mm | 0.0802 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.41 | mm | 0.0616 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.18 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 74.41 | mm | 0.298 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.58 | mm | 0.0372 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.77 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.45518): the printed height is that without distortion.
