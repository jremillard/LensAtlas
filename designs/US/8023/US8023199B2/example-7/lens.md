# Zoom lens, 7 elements, 3.74 to 21.56 mm, f/2.88 to 6

- lens: US8023199B2/example-7
- source: US8023199B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.74 to 21.56
- f_number: 2.88 to 6
- half_field_deg: 52.57 to 8.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 5 aspheric surfaces. The focal length is 3.74 to 21.56 mm at
f/2.88 to 6, with a half field of 52.57 to 8.88 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.74 | 2.88 | 52.57 | 21.16 | 1.75 | 3.88 |
| 2 | 9.8 | 4.6 | 19.275 | 6.32 | 9.65 | 3.6 |
| 3 | 21.56 | 6 | 8.885 | 1.5 | 23.7 | 2.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33 | 0.7 | 1.883 / 40.76 | element 1, asphere |
| 2 | 7.848 | 2.5 | air | asphere |
| 3 | 29.12 | 1.9 | 2.1022 / 16.8 | element 2 |
| 4 | -470.707 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.63 | 1.8 | 1.61881 / 63.85 | element 3, asphere |
| 7 | -21.128 | 0.3 | air | asphere |
| 8 | 8.079 | 1.75 | 1.57099 / 50.8 | element 4 |
| 9 | -20.222 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.574 | 0.8 | air |  |
| 11 | 11.672 | 1.1 | 1.531 / 55.6 | element 6 |
| 12 | 67.163 | d12 | air |  |
| 13 | -14.25 | 1.9 | 1.883 / 40.76 | element 7 |
| 14 | -7.372 | d14 | air | asphere |
| 15 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.99446E-05 | -9.63628E-07 | 2.04237E-10 | 0 |
| 2 | -3.135 | 2.9948E-04 | 1.83296E-06 | -1.23683E-07 | 8.63364E-10 |
| 6 | 0.101 | -7.08773E-04 | 6.60492E-05 | -1.29815E-05 | 7.546E-07 |
| 7 | 0 | 1.81705E-04 | 6.06427E-05 | -1.15239E-05 | 7.82583E-07 |
| 14 | 0 | 1.16896E-03 | -8.05662E-06 | 2.21234E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.74 | mm | 0.015 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.57 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.89 | mm | 0.0196 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 21.56 | mm | 0.0862 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.88 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
