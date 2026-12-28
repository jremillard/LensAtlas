# Zoom lens, 18 elements, 9.91 to 128.78 mm, f/2.85 to 4.6

- lens: US10095010B2/embodiment-8
- source: US10095010B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.91 to 128.78
- f_number: 2.85 to 4.6
- half_field_deg: 33.05 to 3.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 18 elements and 4 aspheric surfaces. The focal length is 9.91 to 128.78
mm at f/2.85 to 4.6, with a half field of 33.05 to 3.29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d9 | d15 | d16 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.91 | 2.85 | 33.05 | 1.37 | 4.46 | 34.47 | 11.29 | 2.98 | 17.18 |
| 2 | 51.67 | 4.1 | 8.16 | 24.01 | 3.65 | 12.64 | 0.95 | 14.38 | 16.11 |
| 3 | 128.78 | 4.6 | 3.29 | 33.71 | 4.64 | 1.95 | 0.95 | 13.75 | 16.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.441 | 1.73 | 1.9165 / 31.6 | element 1 |
| 2 | 47.515 | 6.63 | 1.497 / 81.5 | element 2 |
| 3 | -331.665 | 0.15 | air |  |
| 4 | 63.043 | 3.3 | 1.497 / 81.5 | element 3 |
| 5 | 1937.835 | 0.13 | air |  |
| 6 | 45.623 | 3.48 | 1.76385 / 48.5 | element 4 |
| 7 | 306.587 | d7 | air |  |
| 8 | -144.621 | 0.86 | 1.83481 / 42.7 | element 5 |
| 9 | 13.998 | d9 | air |  |
| 10 | -31.968 | 0.95 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 22.771 | 2.94 | air | asphere |
| 12 | -20.484 | 0.8 | 1.43875 / 94.9 | element 7 |
| 13 | -41.458 | 0.11 | air |  |
| 14 | 69.44 | 1.69 | 1.92286 / 18.9 | element 8 |
| 15 | -77.197 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 18.267 | 4.44 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -84.629 | 3.85 | air | asphere |
| 19 | -196.103 | 0.7 | 1.834 / 37.2 | element 10 |
| 20 | 21.699 | 0.45 | air |  |
| 21 | 30.253 | 3.54 | 1.43875 / 94.9 | element 11 |
| 22 | -25.349 | 0.8 | air |  |
| 23 | 19.304 | 0.58 | 1.95375 / 32.3 | element 12 |
| 24 | 13.881 | 4.39 | 1.48749 / 70.2 | element 13 |
| 25 | -75.273 | d25 | air |  |
| 26 | -124.442 | 2.23 | 1.84666 / 23.8 | element 14 |
| 27 | -16.011 | 0.58 | 1.7859 / 44.2 | element 15 |
| 28 | 23.07 | d28 | air |  |
| 29 | 98.878 | 5.07 | 1.48749 / 70.2 | element 16 |
| 30 | -16.186 | 0.77 | 2.00069 / 25.5 | element 17 |
| 31 | -35.084 | 0.17 | air |  |
| 32 | 33.585 | 4.49 | 1.48749 / 70.2 | element 18 |
| 33 | -35.391 | 6.39 | air |  |
| 34 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 35 | infinity | 6.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.52156E-05 | 1.52174E-07 | 1.30021E-09 |
| 11 | 0 | -7.82277E-05 | 2.8531E-07 | 7.8252E-10 |
| 17 | 0 | -9.01866E-06 | -5.47165E-08 | 3.07282E-10 |
| 18 | 0 | 2.16768E-05 | -7.40304E-08 | 4.56859E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.91 | mm | 0.0396 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.24 | mm | 0.057 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.05 deg, position 1 | 6.45 | mm | 0.129 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 51.67 | mm | 0.207 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.24 | mm | 0.057 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.16 deg, position 2 | 7.41 | mm | 0.148 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 128.78 | mm | 0.515 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.24 | mm | 0.0644 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.29 deg, position 3 | 7.41 | mm | 0.148 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.7634), `ih_2` (calculated 7.61668), `ih_3` (calculated
  7.61503): the printed height is that without distortion.
