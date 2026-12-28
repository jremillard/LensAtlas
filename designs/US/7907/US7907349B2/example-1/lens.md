# Zoom lens, 10 elements, 5.1 to 48.87 mm, f/3.33 to 6

- lens: US7907349B2/example-1
- source: US7907349B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.87
- f_number: 3.33 to 6
- half_field_deg: 41.06 to 4.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 10 elements and 8 aspheric surfaces. The focal length is 5.1 to 48.87 mm at
f/3.33 to 6, with a half field of 41.06 to 4.31 degrees. The table gives 3 positions.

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
| 1 | 5.1 | 3.33 | 41.06 | 0.3 | 16.96 | 5.94 | 2.71 |
| 2 | 15.8 | 5.1 | 12.96 | 9.4 | 8.46 | 15.64 | 2.4 |
| 3 | 48.87 | 6 | 4.31 | 18.97 | 1.9 | 20.8 | 3.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.88 | 1 | 1.92286 / 20.88 | element 1 |
| 2 | 18.175 | 3.9 | 1.59201 / 67.02 | element 2 |
| 3 | -99.663 | d3 | air | asphere |
| 4 | -1218.302 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 5.411 | 3.1 | air | asphere |
| 6 | -37.75 | 1.72 | 1.94595 / 17.98 | element 4 |
| 7 | -11.516 | 0.7 | 1.864 / 40.58 | element 5 |
| 8 | -33.269 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.354 | 2.64 | 1.58313 / 59.46 | element 6, asphere |
| 11 | -36.258 | 0.1 | air | asphere |
| 12 | 7.514 | 1.8 | 1.497 / 81.54 | element 7 |
| 13 | -6.197 | 0.44 | 1.60342 / 38.03 | element 8 |
| 14 | 4.047 | d14 | air |  |
| 15 | 19.124 | 2.62 | 1.497 / 81.54 | element 9 |
| 16 | -17.629 | d16 | air |  |
| 17 | 46.247 | 1.2 | 1.5254 / 55.78 | element 10, asphere |
| 18 | -43.739 | 0.3 | air | asphere |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.03804E-05 | -1.02698E-08 | -8.00039E-12 | 1.50912E-15 | 0 |
| 4 | 0 | -4.52213E-04 | 8.56273E-06 | -5.56902E-08 | -1.94709E-10 | 4.88514E-12 |
| 5 | 0 | -5.70574E-04 | -1.64501E-05 | 1.28041E-06 | -7.5931E-08 | 1.11182E-09 |
| 8 | 0 | -2.75387E-04 | -7.5694E-07 | -3.28406E-07 | 2.12073E-08 | -5.44677E-10 |
| 10 | 0 | 8.55249E-05 | -3.58589E-06 | 8.9169E-06 | -8.43495E-07 | 5.3316E-08 |
| 11 | 0 | 1.13563E-03 | 1.32759E-05 | 1.21566E-05 | -8.66874E-07 | 7.53339E-08 |
| 17 | 0 | -6.75878E-04 | 3.47904E-05 | -3.62323E-06 | 6.43945E-08 | 0 |
| 18 | 0 | 1.33179E-03 | -1.05913E-04 | 8.70045E-08 | 3.74188E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.76 | mm | 0.00704 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.06 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.8 | mm | 0.0632 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.76 | mm | 0.0079 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.87 | mm | 0.195 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.76 | mm | 0.0244 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 1.748), `bf_2` (calculated 1.74092), `bf_3` (calculated
  1.72766): printed BF 1.76 is the plain sum of the image-side spaces (lens file matches the table);
  the paraxial focus of the rounded table differs by up to 0.065 mm.
