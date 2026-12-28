# Zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.86 to 2.88

- lens: US10969564B2/data-5
- source: US10969564B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.7
- f_number: 1.86 to 2.88
- half_field_deg: 35.52 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 7 aspheric surfaces. The focal length is 9.06 to 42.7 mm at f/1.86 to 2.88, with a
half field of 35.52 to 10.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d18 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.86 | 35.52 | 0.38 | 11.97 | 5.3 | 4.27 | 4.49 | 2.2 | 4.76 |
| 2 | 19 | 2.54 | 21.73 | 7.13 | 2.9 | 2.81 | 4.77 | 2.97 | 10.64 | 5.33 |
| 3 | 42.7 | 2.88 | 10.47 | 18.39 | 0.35 | 0.56 | 1 | 11.85 | 13.11 | 5.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.016 | 0.94 | 1.92286 / 18.9 | element 1 |
| 2 | 24.636 | 3.83 | 1.7725 / 49.6 | element 2 |
| 3 | 524.381 | d3 | air |  |
| 4 | 83.629 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 10.976 | 3.86 | air | asphere |
| 6 | -30.948 | 0.55 | 1.883 / 40.8 | element 4 |
| 7 | 35.243 | 0.05 | air |  |
| 8 | 23.631 | 2.04 | 2.00272 / 19.3 | element 5 |
| 9 | -58.394 | 1.09 | air |  |
| 10 | -15.888 | 0.48 | 1.65412 / 39.7 | element 6 |
| 11 | -65.214 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.254 | 2.68 | 1.85135 / 40.1 | element 7, asphere |
| 14 | -111.678 | 0.1 | air | asphere |
| 15 | 13.796 | 2.36 | 1.804 / 46.6 | element 8 |
| 16 | -195.297 | 0.45 | 1.85478 / 24.8 | element 9 |
| 17 | 8.907 | 3.23 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 22.877 | 2.27 | 1.497 / 81.5 | element 10 |
| 20 | -90.5 | d20 | air |  |
| 21 | 35.992 | 1.63 | 1.76802 / 49.2 | element 11, asphere |
| 22 | 434.059 | d22 | air |  |
| 23 | -90.713 | 0.55 | 1.95906 / 17.5 | element 12 |
| 24 | 63.503 | 0.05 | air |  |
| 25 | 22.714 | 1.78 | 1.85135 / 40.1 | element 13, asphere |
| 26 | 77.395 | d26 | air | asphere |
| 27 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.19738E-05 | -5.52495E-07 | 4.65748E-09 | -1.88768E-11 | 0 |
| 5 | -1.97595 | 2.40351E-04 | 1.46776E-07 | -7.54743E-09 | 3.88383E-10 | -3.00886E-12 |
| 13 | 0 | -4.11176E-05 | 3.62581E-07 | -1.09746E-08 | 7.46484E-11 | -8.64287E-13 |
| 14 | 0 | 2.0277E-05 | 2.96434E-07 | -8.55398E-09 | 0 | 0 |
| 21 | 0 | -1.07827E-05 | -9.18784E-08 | 2.14774E-09 | -1.28231E-11 | 0 |
| 25 | 0 | -8.35025E-05 | 4.26152E-07 | -1.61929E-09 | -6.48141E-13 | 0 |
| 26 | 0 | -6.48281E-05 | 5.25379E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.55 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.12 | mm | 0.0285 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.73 deg, position 2 | 7.57 | mm | 0.151 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 42.7 | mm | 0.171 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.23 | mm | 0.0289 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.57187), `ih_3` (calculated 8.43369): the printed height
  is that without distortion.
