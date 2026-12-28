# Zoom lens, 10 elements, 6.558 to 19.133 mm, f/3.55 to 4.4

- lens: US8184388B2/example-5
- source: US8184388B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.558 to 19.133
- f_number: 3.55 to 4.4
- half_field_deg: 31.45 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 3 aspheric surfaces. The focal length
is 6.558 to 19.133 mm at f/3.55 to 4.4, with a half field of 31.45 to 11 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.5581 | 3.55 | 31.44905 | 0.65 | 9.78494 | 5.01853 | 8.32001 |
| 2 | 11.1269 | 3.9214 | 18.58325 | 5.64938 | 4.7927 | 2.95736 | 10.3811 |
| 3 | 19.133 | 4.4003 | 11.00145 | 9.95713 | 0.47 | 0.86209 | 12.47654 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1815 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 8.4567 | 2.21 | air |  |
| 3 | infinity | 8.8 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.25 | air |  |
| 5 | 19.9143 | 1.7 | 1.71999 / 50.23 | element 2 |
| 6 | -18.2418 | d6 | air |  |
| 7 | -25.3495 | 0.54 | 1.7725 / 49.6 | element 3 |
| 8 | 14.0525 | 0.52 | air |  |
| 9 | -1566.4118 | 0.52 | 1.71999 / 50.23 | element 4 |
| 10 | 7.124 | 1.2 | 1.84666 / 23.78 | element 5 |
| 11 | 25.6235 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 10.2144 | 1.35 | 1.58913 / 61.14 | element 6, asphere |
| 14 | 35.516 | d14 | air |  |
| 15 | 6.2851 | 2.8291 | 1.6935 / 53.21 | element 7 |
| 16 | 16.5815 | 0.759 | 1.63387 / 23.38 | element 8 |
| 17 | 100 | 0.68 | 1.92286 / 20.88 | element 9 |
| 18 | 5.9861 | 0.35 | air |  |
| 19 | 6.0036 | 2 | 1.52542 / 55.78 | element 10, asphere |
| 20 | 151.7724 | d20 | air | asphere |
| 21 | infinity | 0.42 | 1.55 / 67 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -9.1918E-05 | -1.045E-07 | 0 |
| 19 | 0 | -3.1583E-05 | 2.1705E-06 | 0 |
| 20 | 0 | 1.74E-03 | 3.47E-05 | 2.8E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5581 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.4207 | mm | 0.0417 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.44905 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.1269 | mm | 0.0445 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.4818 | mm | 0.0499 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.58325 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.133 | mm | 0.0765 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 14.5773 | mm | 0.0583 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.00145 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
