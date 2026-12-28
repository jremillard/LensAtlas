# Zoom lens, 7 elements, 5 to 21.73 mm, f/2.8 to 6

- lens: US8031410B2/example-3
- source: US8031410B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 21.73
- f_number: 2.8 to 6
- half_field_deg: 42.33 to 10.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 6 aspheric surfaces. The focal length is 5 to 21.73 mm at f/2.8 to
6, with a half field of 42.33 to 10.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 42.325 | 16.08 | 7.07 | 0.1 |
| 2 | 11.5 | 4.05 | 18.765 | 4.39 | 7.55 | 4.45 |
| 3 | 21.73 | 6 | 10.03 | 0.1 | 8.25 | 11.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.874 | 1.9 | air | asphere |
| 3 | 14.795 | 1.73 | 2.1022 / 16.8 | element 2, asphere |
| 4 | 40.47 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.566 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 22.306 | 0.5 | 1.90366 / 31.32 | element 4 |
| 8 | 5.05 | 2.15 | 1.60738 / 56.81 | element 5 |
| 9 | -23.492 | 0.1 | air |  |
| 10 | 15.155 | 1.57 | 1.497 / 81.54 | element 6 |
| 11 | -32.396 | d11 | air |  |
| 12 | -3.4 | 1 | 1.497 / 81.54 | element 7, asphere |
| 13 | -5.534 | d13 | air |  |
| 14 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.20058E-04 | 3.10909E-05 | -7.92171E-07 | 6.10314E-09 |
| 2 | 0 | -1.12448E-03 | 3.27663E-05 | 8.21328E-07 | -5.94616E-08 |
| 3 | 0 | -8.0054E-04 | 6.76366E-07 | 0 | 0 |
| 4 | 0 | -7.01577E-04 | -3.25633E-06 | 0 | 0 |
| 6 | -0.352 | -3.72388E-04 | 3.72034E-06 | -2.32283E-07 | 0 |
| 12 | -0.313 | -4.13323E-04 | -2.24764E-05 | -1.05345E-07 | -1.09212E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.325 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.95 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 21.73 | mm | 0.0869 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.51 | mm | 0.05 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
