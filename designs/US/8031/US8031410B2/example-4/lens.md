# Zoom lens, 6 elements, 5 to 21.74 mm, f/2.82 to 6

- lens: US8031410B2/example-4
- source: US8031410B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 21.74
- f_number: 2.82 to 6
- half_field_deg: 42.22 to 10.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 5 to 21.74 mm at f/2.82
to 6, with a half field of 42.22 to 10.04 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5 | 2.82 | 42.215 | 19.26 | 6.57 | 1.59 |
| 2 | 11.5 | 4.05 | 18.855 | 6.23 | 6.87 | 6.58 |
| 3 | 21.74 | 6 | 10.045 | 1.5 | 7.25 | 14.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -210.382 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.789 | 1.7 | air | asphere |
| 3 | 10.45 | 1.73 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 25.332 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.601 | 2.4 | 1.51633 / 64.14 | element 3, asphere |
| 7 | 12.564 | 0.5 | 1.90366 / 31.32 | element 4 |
| 8 | 4.208 | 2.15 | 1.60738 / 56.81 | element 5 |
| 9 | -15.782 | d9 | air | asphere |
| 10 | -3.732 | 1 | 1.497 / 81.54 | element 6, asphere |
| 11 | -5.294 | d11 | air |  |
| 12 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.54677E-04 | 3.5273E-05 | -8.75691E-07 | 6.80601E-09 |
| 2 | 0 | -1.07615E-03 | 3.88899E-05 | 8.22463E-07 | -6.49599E-08 |
| 3 | 0 | -4.41705E-04 | 1.51983E-05 | 3.99161E-08 | -1.42829E-09 |
| 4 | 0 | -3.35156E-04 | 1.06471E-05 | -7.58852E-08 | 9.34243E-10 |
| 6 | -0.343 | -2.33902E-04 | -2.45066E-06 | 8.94586E-07 | 0 |
| 9 | 12.523 | 1.04221E-03 | 2.99909E-05 | -6.60241E-07 | 4.57366E-07 |
| 10 | -0.445 | -8.04839E-04 | -5.12295E-05 | -1.58345E-06 | -2.72685E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.09 | mm | 0.0124 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.215 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.08 | mm | 0.0323 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.91 | mm | 0.0636 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
