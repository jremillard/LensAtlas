# Zoom lens, 12 elements, 4.1 to 49.2 mm, f/3.32 to 6.09

- lens: US8107171B2/embodiment-2
- source: US8107171B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 49.2
- f_number: 3.32 to 6.09
- half_field_deg: 44.06 to 4.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 4.1 to 49.2 mm
at f/3.32 to 6.09, with a half field of 44.06 to 4.44 degrees. The table gives 3 positions.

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
| 1 | 4.1 | 3.32 | 44.06 | 0.7 | 17.68 | 0.5 | 2.08 | 5.85 |
| 2 | 13.85 | 4.64 | 15.48 | 12.38 | 4.21 | 1.06 | 4.34 | 10.21 |
| 3 | 49.2 | 6.09 | 4.44 | 28.41 | 0.5 | 0.7 | 16.95 | 7.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.074 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 32.302 | 3.2 | 1.497 / 81.5 | element 2 |
| 3 | 360.632 | 0.2 | air |  |
| 4 | 30.037 | 2.6 | 1.6968 / 55.5 | element 3 |
| 5 | 117.051 | d5 | air |  |
| 6 | -208.724 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.185 | 3.33 | air | asphere |
| 8 | -99.402 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 27.189 | 0.2 | air |  |
| 10 | 11.929 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 39.178 | d11 | air |  |
| 12 | 7.196 | 1.3 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -29.56 | 1 | air | asphere |
| 14 | infinity | 1 | air | stop |
| 15 | 14.252 | 0.6 | 1.92286 / 18.9 | element 8 |
| 16 | 7.037 | 0.4 | air |  |
| 17 | 411.445 | 1.2 | 1.60311 / 60.6 | element 9 |
| 18 | -7.895 | d18 | air |  |
| 19 | -38.702 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 16.344 | d20 | air |  |
| 21 | 14.606 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -27.378 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | 186.352 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.20106 | 6.85364E-04 | 7.17245E-06 | -4.3688E-08 | 1.0984E-09 |
| 12 | -0.975517 | 3.91334E-05 | 3.84575E-06 | 2.18563E-08 | 2.82694E-07 |
| 13 | -108.163 | -5.59344E-05 | 3.70488E-05 | -2.66289E-06 | 4.33412E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.78 | mm | 0.0271 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.06 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.85 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.14 | mm | 0.0446 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.48 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 49.2 | mm | 0.197 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.44 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
