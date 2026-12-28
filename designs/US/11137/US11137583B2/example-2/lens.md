# Zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88

- lens: US11137583B2/example-2
- source: US11137583B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 53.35
- f_number: 3.63 to 5.88
- half_field_deg: 36.29 to 14.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image capturing apparatus". It
has 7 elements and 4 aspheric surfaces. The focal length is 18.6 to 53.35 mm at f/3.63 to 5.88, with
a half field of 36.29 to 14.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 18.6 | 3.63 | 36.29 | 46.41 | 38.39 |
| 2 | 34 | 5.88 | 21.89 | 15.78 | 55.11 |
| 3 | 53.35 | 5.88 | 14.36 | 2.36 | 76.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -382.346 | 1.3 | 1.60311 / 60.6 | element 1 |
| 2 | 21.029 | 1.5 | air |  |
| 3 | 18.152 | 2 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 13.043 | 11.6 | air | asphere |
| 5 | 29.859 | 3.4 | 1.84666 / 23.8 | element 3 |
| 6 | 42.351 | d6 | air |  |
| 7 | infinity | 0.26 | air | stop |
| 8 | 14.772 | 7 | 1.48749 / 70.2 | element 4 |
| 9 | -65.066 | 4.07 | air |  |
| 10 | -22.712 | 0.55 | 1.7859 / 44.2 | element 5 |
| 11 | 22.72 | 0.34 | air |  |
| 12 | 21.253 | 1.56 | 1.5311 / 55.9 | element 6, asphere |
| 13 | 17.93 | 0.14 | air | asphere |
| 14 | 19.143 | 6.07 | 1.497 / 81.5 | element 7 |
| 15 | -15.847 | 5.71 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -6.25403E-05 | 3.71513E-07 | -3.02162E-09 | 1.14069E-11 | -1.76153E-14 |
| 4 | -0.412921 | -8.34139E-05 | 4.54675E-07 | -4.77398E-09 | 2.1033E-11 | -3.88298E-14 |
| 12 | 0 | -1.21499E-04 | -7.49459E-07 | -1.74915E-08 | 6.85768E-10 | -4.95317E-12 |
| 13 | 0 | -3.14317E-05 | -7.50425E-07 | -1.05703E-08 | 5.5178E-10 | -4.20985E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.39 | mm | 0.154 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.29 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.11 | mm | 0.22 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.89 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 53.35 | mm | 0.213 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.11 | mm | 0.304 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.36 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 11.9424), `ih_2` (calculated 13.1798): the printed height
  is that without distortion.
