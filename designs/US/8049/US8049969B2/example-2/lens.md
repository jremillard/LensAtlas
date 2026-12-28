# Zoom lens, 8 elements, 4.53 to 30.44 mm, f/2.9 to 6

- lens: US8049969B2/example-2
- source: US8049969B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 30.44
- f_number: 2.9 to 6
- half_field_deg: 44.13 to 7.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 4.53 to 30.44 mm at
f/2.9 to 6, with a half field of 44.13 to 7.17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53 | 2.9 | 44.13 | 27.1 | 1.2 | 2.1 | 1.08 |
| 2 | 14.89 | 4.81 | 14.49 | 4.85 | 4.94 | 6 | 4.38 |
| 3 | 30.44 | 6 | 7.175 | 1.75 | 11 | 13.96 | 2.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.085 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.515 | 2.6 | air | asphere |
| 3 | 8.681 | 2 | 2.00179 / 19.31 | element 2, asphere |
| 4 | 12.705 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 6.637 | 2.5 | 1.497 / 81.54 | element 3, asphere |
| 7 | -17.171 | 0.05 | air | asphere |
| 8 | 6.183 | 2.25 | 1.85135 / 40.1 | element 4 |
| 9 | 42.241 | 0.5 | 2.0033 / 28.27 | element 5 |
| 10 | 3.861 | 1.2 | air |  |
| 11 | 8.97 | 1 | 1.497 / 81.54 | element 6 |
| 12 | 21.203 | d12 | air |  |
| 13 | -7.462 | 0.7 | 1.497 / 81.54 | element 7 |
| 14 | -18.924 | d14 | air |  |
| 15 | 15.416 | 3.17 | 1.51633 / 64.14 | element 8, asphere |
| 16 | -12.516 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.29137E-04 | -4.50999E-06 | 1.99488E-08 | 0 |
| 2 | 0 | -2.03591E-04 | 1.79654E-05 | -3.02319E-07 | -1.66204E-10 |
| 3 | 0 | -5.89201E-04 | 1.10287E-05 | 2.25865E-09 | 0 |
| 4 | 0 | -3.39499E-04 | 8.85413E-06 | 1.07611E-07 | 0 |
| 6 | 0 | -3.6E-04 | -5.82345E-06 | -1.09751E-08 | 0 |
| 7 | 0 | 1.52781E-04 | -3.97734E-06 | 1.74356E-07 | 0 |
| 15 | 0 | -4.96638E-05 | 6.61631E-07 | -1.17857E-07 | -4.89841E-10 |
| 16 | 0 | 2.37635E-04 | -3.15619E-06 | -3.45943E-08 | -1.4387E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.58 | mm | 0.0103 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.13 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.89 | mm | 0.0596 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.88 | mm | 0.0235 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 30.44 | mm | 0.122 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.01 | mm | 0.016 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
