# Zoom lens, 12 elements, 5.08 to 68.26 mm, f/2.94 to 6.09

- lens: US8107171B2/embodiment-4
- source: US8107171B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 68.26
- f_number: 2.94 to 6.09
- half_field_deg: 37.8 to 3.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.08 to 68.26
mm at f/2.94 to 6.09, with a half field of 37.8 to 3.22 degrees. The table gives 3 positions.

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
| 1 | 5.08 | 2.94 | 37.8 | 0.88 | 15.81 | 0.9 | 0.97 | 8.44 |
| 2 | 23.62 | 5 | 9.28 | 10.88 | 2.19 | 1.55 | 1.31 | 19.95 |
| 3 | 68.26 | 6.09 | 3.22 | 22.39 | 0.72 | 2.01 | 25.09 | 9.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.583 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.322 | 2.5 | 1.497 / 81.5 | element 2 |
| 3 | 729.82 | 0.2 | air |  |
| 4 | 26.701 | 1.95 | 1.6968 / 55.5 | element 3 |
| 5 | 146.721 | d5 | air |  |
| 6 | -467.408 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.837 | 2.39 | air | asphere |
| 8 | -28.474 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 18.155 | 0.2 | air |  |
| 10 | 10.617 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 44.585 | d11 | air |  |
| 12 | 7.918 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -77.474 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 14.846 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.926 | 0.44 | air |  |
| 17 | 31.075 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -9.535 | d18 | air |  |
| 19 | -20.11 | 0.5 | 1.497 / 81.5 | element 10 |
| 20 | 31.122 | d20 | air |  |
| 21 | 17.648 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -45.634 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | 468.233 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.02378 | 6.84596E-04 | 1.5586E-05 | -2.66856E-07 | 2.3745E-08 |
| 12 | -2.08649 | 2.15383E-04 | -6.03047E-06 | 2.3529E-06 | -1.40192E-07 |
| 13 | 110.745 | 1.77179E-04 | -2.7239E-06 | 2.26783E-06 | -1.31392E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.0203 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.37 | mm | 0.0375 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.8 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 23.62 | mm | 0.0945 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.87 | mm | 0.0835 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.28 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 68.26 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.95 | mm | 0.0398 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.22 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
