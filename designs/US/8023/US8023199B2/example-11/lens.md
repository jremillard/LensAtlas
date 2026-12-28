# Zoom lens, 6 elements, 4.53 to 21.74 mm, f/3.5 to 6

- lens: US8023199B2/example-11
- source: US8023199B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53 to 21.74
- f_number: 3.5 to 6
- half_field_deg: 33.35 to 6.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 10 aspheric surfaces. The focal length is 4.53 to 21.74 mm at
f/3.5 to 6, with a half field of 33.35 to 6.58 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 4.53 | 3.5 | 33.355 | 20.89 | 9.17 |
| 2 | 9.8 | 4.73 | 14.66 | 7.71 | 14.58 |
| 3 | 21.74 | 6 | 6.585 | 1.5 | 26.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.941 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.7 | 1.52 | air | asphere |
| 3 | 13.067 | 2 | 2.0017 / 20.6 | element 2, asphere |
| 4 | 55.782 | d4 | air | asphere |
| 5 | infinity | 0.3 | air | stop |
| 6 | 5.409 | 2 | 1.6516 / 58.55 | element 3, asphere |
| 7 | -26.684 | 0.1 | air | asphere |
| 8 | 46.622 | 1.75 | 1.902 / 25.1 | element 4, asphere |
| 9 | -25.074 | 0.6 | 1.90366 / 31.32 | element 5 |
| 10 | 4.726 | 0.6 | air | asphere |
| 11 | 9.779 | 1.8 | 1.497 / 81.54 | element 6, asphere |
| 12 | -9.725 | d12 | air | asphere |
| 13 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.96735E-04 | -5.86402E-06 | 2.68139E-08 | 0 |
| 2 | -3.135 | 1.06684E-03 | 3.90797E-07 | 1.06988E-07 | 5.40454E-09 |
| 3 | 0 | -4.60151E-04 | 0 | 0 | 0 |
| 4 | 0 | -3.68226E-04 | -5.80043E-06 | -1.2768E-07 | 0 |
| 6 | -0.454 | -1.98428E-05 | 3.40216E-05 | -5.53012E-06 | 7.546E-07 |
| 7 | 0 | 5.25522E-04 | 3.55408E-05 | -4.55674E-06 | 9.08474E-07 |
| 8 | 0 | -6.1507E-05 | 7.18222E-06 | -8.3523E-07 | 0 |
| 10 | 0 | 4.45145E-04 | 1.61644E-05 | 5.46733E-06 | 0 |
| 11 | 0 | 1.64232E-04 | 9.08926E-05 | 5.96204E-06 | 0 |
| 12 | 0 | -7.61266E-04 | 3.7679E-05 | -5.95767E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53 | mm | 0.0181 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.46 | mm | 0.0418 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.355 deg, position 1 | 2.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.87 | mm | 0.0635 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 21.74 | mm | 0.087 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.12 | mm | 0.112 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
