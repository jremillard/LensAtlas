# Zoom lens, 17 elements, 24.8 to 67.9 mm, f/2.92

- lens: US11906716B2/example-7
- source: US11906716B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 2.92
- half_field_deg: 42.55 to 16.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/2.92, with a half field of 42.55 to 16.92 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 2.92 | 42.55 | 1.8 | 19.119 | 9.354 | 5.286 | 2.861 | 6.143 | 11.754826 |
| 2 | 50 | 2.92 | 22.62 | 21.061 | 6.127 | 3.967 | 14.229 | 3.58 | 2.841 | 23.480029 |
| 3 | 67.9 | 2.92 | 16.92 | 29.93 | 2 | 1.5 | 18.845 | 2.713 | 2.028 | 28.759257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.0188 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 98.2637 | 5.2 | 1.755 / 52.33 | element 2 |
| 3 | 281.136 | 0.2 | air |  |
| 4 | 58.7593 | 5.7 | 1.7725 / 49.62 | element 3 |
| 5 | 135 | d5 | air |  |
| 6 | 221.1138 | 2 | 1.74389 / 49.53 | element 4, asphere |
| 7 | 18.6091 | 9.662 | air |  |
| 8 | -58.766 | 1.3 | 1.7725 / 49.62 | element 5 |
| 9 | 58.766 | 0.506 | air |  |
| 10 | 39.8268 | 6.4 | 1.72825 / 28.38 | element 6 |
| 11 | -48.588 | 1.773 | air |  |
| 12 | -26.6513 | 1.3 | 1.618 / 63.34 | element 7 |
| 13 | -70.718 | d13 | air |  |
| 14 | infinity | 1.702 | air | stop |
| 15 | 71.3 | 2.5 | 1.6937 / 53.32 | element 8, asphere |
| 16 | 121.5261 | 0.202 | air |  |
| 17 | 38.6117 | 5.9 | 1.59319 / 67.9 | element 9 |
| 18 | -111.3842 | d18 | air |  |
| 19 | 66.4297 | 1.3 | 1.738 / 32.33 | element 10 |
| 20 | 19.707 | 9.7 | 1.49782 / 82.57 | element 11 |
| 21 | -49.1811 | d21 | air |  |
| 22 | -23.716 | 1.2 | 1.72047 / 34.71 | element 12 |
| 23 | -55.5303 | 0.2 | air |  |
| 24 | 103.5406 | 5.98 | 1.59349 / 67 | element 13 |
| 25 | -32.7186 | d25 | air |  |
| 26 | -75.1626 | 3.736 | 1.79189 / 45.04 | element 14 |
| 27 | -39.1303 | d27 | air | asphere |
| 28 | -44.6016 | 3 | 1.94594 / 17.98 | element 15 |
| 29 | -32.9994 | 0.201 | air |  |
| 30 | -101.4301 | 1.5 | 1.85207 / 40.15 | element 16, asphere |
| 31 | 85.485 | 7.927 | air |  |
| 32 | -25.8904 | 1.4 | 1.58913 / 61.22 | element 17 |
| 33 | -45.0397 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.47971E-06 | -6.22095E-09 | 1.44104E-11 | -2.08855E-14 | 2.0191E-17 |
| 15 | 0 | -4.50985E-06 | 2.81159E-10 | -2.63745E-12 | -4.80538E-15 | 0 |
| 27 | 0 | 1.09182E-05 | -2.25976E-08 | 1.43325E-10 | -4.96895E-13 | 6.7782E-16 |
| 30 | 0 | -2.19229E-06 | -2.44256E-08 | 6.38954E-11 | -1.65927E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.55 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.48 | mm | 0.0939 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 28.76 | mm | 0.115 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
