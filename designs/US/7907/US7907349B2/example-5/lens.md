# Zoom lens, 11 elements, 5.1 to 48.86 mm, f/3.26 to 6

- lens: US7907349B2/example-5
- source: US7907349B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.86
- f_number: 3.26 to 6
- half_field_deg: 40.89 to 4.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.1 to 48.86 mm at
f/3.26 to 6, with a half field of 40.89 to 4.32 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.26 | 40.89 | 0.3 | 16.84 | 5.59 | 2.7 |
| 2 | 15.8 | 5.08 | 13 | 8.95 | 8.23 | 15.6 | 2.41 |
| 3 | 48.86 | 6 | 4.32 | 18.78 | 1.89 | 20.83 | 3.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.7 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 18.012 | 3.9 | 1.59201 / 67.02 | element 2 |
| 3 | -102.764 | d3 | air | asphere |
| 4 | -8030.03 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.388 | 3.1 | air | asphere |
| 6 | -40.199 | 1.72 | 1.94595 / 17.98 | element 4 |
| 7 | -11.633 | 0.7 | 1.864 / 40.58 | element 5 |
| 8 | -34.847 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.354 | 1.6 | 1.58313 / 59.46 | element 6, asphere |
| 11 | 5.033 | 1.3 | 1.58421 / 60.8 | element 7 |
| 12 | -41.162 | 0.1 | air | asphere |
| 13 | 7.397 | 1.8 | 1.497 / 81.54 | element 8 |
| 14 | -6.139 | 0.44 | 1.60342 / 38.03 | element 9 |
| 15 | 4.076 | d15 | air |  |
| 16 | 20.782 | 2.62 | 1.497 / 81.54 | element 10 |
| 17 | -16.559 | d17 | air |  |
| 18 | 46.247 | 1.2 | 1.5254 / 55.78 | element 11, asphere |
| 19 | -43.569 | 0.3 | air | asphere |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.02574E-05 | -8.39719E-09 | -2.64754E-11 | 6.83943E-14 | 0 |
| 4 | 0 | -4.53875E-04 | 8.57002E-06 | -5.72889E-08 | -1.82066E-10 | 5.38084E-12 |
| 5 | 0 | -5.72218E-04 | -1.74178E-05 | 1.29422E-06 | -7.64954E-08 | 1.117E-09 |
| 8 | 0 | -2.79269E-04 | -5.09169E-07 | -3.54014E-07 | 2.17717E-08 | -5.52704E-10 |
| 10 | 0 | 7.16997E-05 | -5.79853E-06 | 8.68128E-06 | -8.87271E-07 | 5.14981E-08 |
| 12 | 0 | 1.16525E-03 | 1.42264E-05 | 1.18891E-05 | -9.27354E-07 | 7.40194E-08 |
| 18 | 0 | -6.75878E-04 | 3.47904E-05 | -3.62323E-06 | 6.43945E-08 | 0 |
| 19 | 0 | 1.33179E-03 | -1.05913E-04 | 8.70045E-08 | 3.74188E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.89 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.76 | mm | 0.0079 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.86 | mm | 0.195 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.76 | mm | 0.0244 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 1.74203), `bf_3` (calculated 1.73503): printed BF 1.76 is
  the plain sum of the image-side spaces (lens file matches the table); the paraxial focus of the
  rounded table differs by up to 0.065 mm.
