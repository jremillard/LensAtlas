# Zoom lens, 11 elements, 3.95 to 27.38 mm, f/1.65 to 4

- lens: US10310240B2/data-6
- source: US10310240B2
- example: Numerical Data 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.95 to 27.38
- f_number: 1.65 to 4
- half_field_deg: 58.2 to 8.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 3.95 to 27.38
mm at f/1.65 to 4, with a half field of 58.2 to 8.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.95 | 1.65 | 58.2 | 0.6 | 40.61 | 1.5 | 3.14 | 1 |
| 2 | 14.75 | 2.59 | 16.4 | 24.37 | 8.25 | 5.26 | 1.98 | 6.98 |
| 3 | 27.38 | 4 | 8.98 | 22.48 | 0.84 | 8.17 | 4.43 | 10.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.79 | 5.01 | 1.60311 / 60.6 | element 1 |
| 2 | 88.205 | d2 | air |  |
| 3 | 45.509 | 1.2 | 1.8515 / 40.8 | element 2 |
| 4 | 10.521 | 6.56 | air |  |
| 5 | 65.472 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 18.69 | 4.74 | air |  |
| 7 | -18.602 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | -137.681 | 0.15 | air |  |
| 9 | 42.159 | 1.92 | 1.92286 / 18.9 | element 5 |
| 10 | -242.367 | d10 | air |  |
| 11 | 11.959 | 4.3 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -28.531 | 2.03 | air | asphere |
| 13 | infinity | 1.39 | air | stop |
| 14 | 14.433 | 0.5 | 2.00069 / 25.5 | element 7 |
| 15 | 7.766 | 4.46 | 1.4971 / 81.6 | element 8 |
| 16 | -16.473 | d16 | air | asphere |
| 17 | 240.359 | 0.5 | 1.497 / 81.5 | element 9 |
| 18 | 6.452 | d18 | air |  |
| 19 | -30 | 0.5 | 1.497 / 81.5 | element 10 |
| 20 | 50 | d20 | air |  |
| 21 | 17.09 | 2.71 | 1.59522 / 67.7 | element 11 |
| 22 | -18.58 | 3.04 | air |  |
| 23 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.0410535 | -6.81622E-05 | -7.56211E-07 | 1.57624E-08 | -1.43358E-10 |
| 12 | 0 | 1.19898E-04 | -1.07739E-06 | 2.20808E-08 | -1.7364E-10 |
| 16 | 1.58083 | 1.14026E-04 | 5.30962E-07 | -1.70318E-08 | 2.45225E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 58.2 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 14.75 | mm | 0.059 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.4 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 27.38 | mm | 0.11 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.85 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.98 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
