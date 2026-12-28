# Zoom lens, 10 elements, 3.83 to 18.385 mm, f/3.98 to 6.53

- lens: US8964302B2/example-4
- source: US8964302B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.83 to 18.385
- f_number: 3.98 to 6.53
- half_field_deg: 45.25 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having zoom lens". It
has 10 elements and 11 aspheric surfaces. The focal length is 3.83 to 18.385 mm at f/3.98 to 6.53,
with a half field of 45.25 to 11.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.83 | 3.978 | 45.25 | 0.5 | 5.963 | 9.179 | 2 | 1.149 |
| 2 | 10 | 4.5 | 20.3 | 4.125 | 2.338 | 4.665 | 4.267 | 3.396 |
| 3 | 18.385 | 6.528 | 11.4 | 5.563 | 0.9 | 1 | 7.37 | 3.958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.224 | 0.4 | 2.0017 / 20.6 | element 1 |
| 2 | 8.624 | 2.026 | air |  |
| 3 | infinity | 7.9 | 1.92286 / 20.88 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.55 | 2.592 | 1.7432 / 49.29 | element 2, asphere |
| 6 | -12.367 | d6 | air | asphere |
| 7 | -9.751 | 0.5 | 1.8061 / 40.88 | element 3, asphere |
| 8 | 4.956 | 1.327 | air | asphere |
| 9 | 11.679 | 2 | 1.84666 / 23.78 | element 4 |
| 10 | -8.453 | 0.705 | air |  |
| 11 | -5.529 | 0.4 | 1.91082 / 35.25 | element 5 |
| 12 | -16.191 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.075 | 2.979 | 1.4971 / 81.56 | element 6, asphere |
| 15 | -8.479 | 3.491 | air | asphere |
| 16 | 236.566 | 0.4 | 2.001 / 29.13 | element 7 |
| 17 | 4.428 | 2.527 | 1.4971 / 81.56 | element 8 |
| 18 | -11.299 | d18 | air | asphere |
| 19 | -13.668 | 0.6 | 1.53071 / 55.69 | element 9, asphere |
| 20 | 9.455 | d20 | air | asphere |
| 21 | 12.474 | 3.409 | 1.53071 / 55.69 | element 10, asphere |
| 22 | -7.809 | 1.884 | air | asphere |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.5228E-04 | -8.8357E-07 | 7.4493E-08 | -4.5899E-09 | -1.0472E-20 |
| 6 | 0 | 1.6162E-04 | -1.0807E-06 | 4.9184E-08 | -3.4588E-09 | 1.1864E-20 |
| 7 | 0 | 2.4991E-04 | 3.1939E-05 | -2.1248E-06 | 0 | -4.7889E-21 |
| 8 | 0.5329 | -3.0224E-03 | -4.4638E-06 | -2.8568E-06 | -3.7233E-07 | -3.8813E-21 |
| 14 | 0 | -5.7955E-04 | -1.3733E-05 | 6.9906E-07 | -6.3412E-08 | 0 |
| 15 | 0 | 9.9957E-04 | -1.6767E-05 | 5.5567E-07 | -4.7156E-08 | 0 |
| 18 | 0 | -5.1917E-04 | 2.7281E-05 | -6.384E-07 | -2.3625E-08 | 0 |
| 19 | 0 | -5.9562E-04 | 6.4084E-04 | -8.2563E-05 | 2.3558E-06 | -1.3765E-22 |
| 20 | 0 | -4.9051E-04 | 6.6459E-04 | -8.3212E-05 | 2.7646E-06 | -7.1137E-23 |
| 21 | 0 | 1.3635E-03 | -7.8212E-05 | 1.5954E-06 | -1.3449E-08 | 4.4192E-12 |
| 22 | 0 | 3.7006E-03 | -2.1949E-04 | 5.5607E-06 | -5.1E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.83 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.4138 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.25 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.4138 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.385 | mm | 0.0735 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.4135 | mm | 0.0137 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
