# Zoom lens, 10 elements, 5.1 to 48.87 mm, f/3.28 to 6.15

- lens: US7907349B2/example-3
- source: US7907349B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.87
- f_number: 3.28 to 6.15
- half_field_deg: 40.98 to 4.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.1 to 48.87 mm at
f/3.28 to 6.15, with a half field of 40.98 to 4.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.28 | 40.985 | 0.3 | 16.97 | 5.81 | 2.71 |
| 2 | 15.8 | 5.11 | 12.95 | 9.45 | 8.5 | 15.6 | 2.4 |
| 3 | 48.87 | 6.15 | 4.325 | 18.95 | 1.9 | 21.34 | 3.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.311 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 18.484 | 3.9 | 1.59201 / 67.02 | element 2 |
| 3 | -94.596 | d3 | air | asphere |
| 4 | 6068.015 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.384 | 3.1 | air | asphere |
| 6 | -40.473 | 1.72 | 1.94595 / 17.98 | element 4 |
| 7 | -11.691 | 0.7 | 1.864 / 40.58 | element 5 |
| 8 | -35.085 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.344 | 2.66 | 1.58313 / 59.46 | element 6, asphere |
| 11 | -36.178 | 0.1 | air | asphere |
| 12 | 7.608 | 1.76 | 1.497 / 81.54 | element 7 |
| 13 | -6.207 | 0.5 | 1.60342 / 38.03 | element 8 |
| 14 | 4.052 | d14 | air |  |
| 15 | 18.403 | 2.71 | 1.497 / 81.54 | element 9 |
| 16 | -18.642 | d16 | air |  |
| 17 | 46.247 | 1.2 | 1.497 / 81.54 | element 10, asphere |
| 18 | -37.893 | 0.3 | air | asphere |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.02923E-05 | -7.65535E-09 | -3.7668E-11 | 1.18482E-13 | 0 |
| 4 | 0 | -4.67586E-04 | 8.42186E-06 | -4.77011E-08 | -1.45532E-10 | 3.01974E-12 |
| 5 | 0 | -5.90182E-04 | -1.81768E-05 | 1.29897E-06 | -7.86655E-08 | 1.18153E-09 |
| 8 | 0 | -2.79496E-04 | -6.29157E-07 | -3.19088E-07 | 2.12719E-08 | -5.57928E-10 |
| 10 | 0 | 8.26977E-05 | -4.14285E-06 | 9.03688E-06 | -8.61447E-07 | 5.45347E-08 |
| 11 | 0 | 1.14367E-03 | 1.37227E-05 | 1.20181E-05 | -8.74882E-07 | 8.10614E-08 |
| 17 | 0 | -6.75878E-04 | 3.47904E-05 | -3.62323E-06 | 6.43945E-08 | 0 |
| 18 | 0 | 1.33179E-03 | -1.05913E-04 | 8.70045E-08 | 3.74188E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.985 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.76 | mm | 0.0079 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 48.87 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.76 | mm | 0.0244 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 1.77837), `bf_2` (calculated 1.81236), `bf_3` (calculated
  1.82449): printed BF 1.76 is the plain sum of the image-side spaces (lens file matches the table);
  the paraxial focus of the rounded table differs by up to 0.065 mm.
