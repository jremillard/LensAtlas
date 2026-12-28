# Zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.63

- lens: US8786956B2/example-1
- source: US8786956B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.6 to 4.63
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 10 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.6 to 4.63, with a half field of 49.54 to 31.64 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.225 | 3.6 | 49.536 | 21.026 | 1.816 | 3.738 | 1.999286 |
| 2 | 12.728 | 4.011 | 40.355 | 9.903 | 4.27 | 5.772 | 1.999235 |
| 3 | 17.55 | 4.627 | 31.643 | 2.214 | 6.827 | 9.612 | 1.999237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.418 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 17.361 | 7.023 | air | asphere |
| 3 | -49.667 | 1.2 | 1.6968 / 55.48 | element 2 |
| 4 | 15.16 | 4.932 | air |  |
| 5 | 29.015 | 2.785 | 1.90366 / 31.31 | element 3 |
| 6 | 4533.499 | d6 | air |  |
| 7 | 14.42 | 1.988 | 1.51742 / 52.16 | element 4 |
| 8 | -140.565 | 1.5 | air |  |
| 9 | infinity | 7.229 | air | stop |
| 10 | -13.148 | 1.4 | 1.90366 / 31.31 | element 5 |
| 11 | -44.448 | 0.3 | air |  |
| 12 | 12.256 | 0.7 | 1.83481 / 42.72 | element 6 |
| 13 | 8.499 | 4.638 | 1.497 / 81.61 | element 7 |
| 14 | -18.648 | 0.3 | air |  |
| 15 | 39.681 | 2 | 1.58313 / 59.38 | element 8 |
| 16 | -753.937 | d16 | air | asphere |
| 17 | 38.598 | 0.8 | 1.8061 / 40.73 | element 9 |
| 18 | 17.875 | d18 | air |  |
| 19 | 44.781 | 2.526 | 1.48749 / 70.45 | element 10 |
| 20 | -147.013 | 11 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.07354E-04 | -7.59821E-07 | 3.63835E-09 | -1.14626E-11 | 2.14451E-14 | -1.82714E-17 |
| 2 | 0 | 9.53625E-05 | -3.07547E-07 | -6.67777E-09 | 7.05142E-11 | -3.40278E-13 | 5.63241E-16 |
| 16 | 0 | 1.68643E-04 | -4.76506E-07 | 3.84846E-08 | -9.55851E-10 | 7.45116E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.634 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
