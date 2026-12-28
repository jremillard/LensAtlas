# Zoom lens, 12 elements, 4.76 to 16.83 mm, f/3.69 to 5.63

- lens: US7911706B2/example-2
- source: US7911706B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 16.83
- f_number: 3.69 to 5.63
- half_field_deg: 40.06 to 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 16.83 mm at f/3.69 to 5.63, with a half field of 40.06 to 12.25 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.69 | 40.065 | 1.2428 | 8.8916 | 6.9489 | 5.5049 | 0.604106 |
| 2 | 10.8344 | 4.63 | 18.73 | 7.0385 | 3.0958 | 3.3971 | 9.0566 | 0.605038 |
| 3 | 16.83 | 5.63 | 12.25 | 9.0846 | 1.05 | 1.1 | 11.3537 | 0.607564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.0157 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 8.8935 | 1.93 | air |  |
| 3 | 21.2986 | 0.8 | 2.00069 / 25.46 | element 2 |
| 4 | 16.1029 | 1.5 | air |  |
| 5 | infinity | 9.6 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 19.6885 | 2.55 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -16.7162 | d8 | air |  |
| 9 | -71.9418 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 9.2063 | 1.22 | air | asphere |
| 11 | -14.8404 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 10.8518 | 1.31 | 1.94594 / 17.98 | element 6 |
| 13 | -67.4208 | d13 | air |  |
| 14 | 5.9953 | 1.45 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -36.9608 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 13.8168 | 1.85 | 1.64 / 60.08 | element 8 |
| 18 | -4.0035 | 0.8 | 1.83481 / 42.71 | element 9 |
| 19 | 8.2259 | d19 | air |  |
| 20 | 11.913 | 2.09 | 1.58913 / 61.25 | element 10 |
| 21 | -11.2129 | 0.2 | air | asphere |
| 22 | 5.9451 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 64.9268 | 0.8 | 1.84666 / 23.78 | element 12 |
| 24 | 5.6786 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -4.6294 | 1.6073E-05 | -4.6863E-07 | 4.0036E-09 | -2.0969E-11 |
| 10 | -10 | 1.5122E-03 | -5.1954E-05 | 1.0103E-06 | 3.8507E-08 |
| 14 | -0.5482 | 1.7174E-04 | 1.984E-05 | 1.6119E-08 | 4.3659E-08 |
| 21 | 5.5379 | 8.9943E-04 | 2.2966E-05 | -4.2505E-07 | 8.1325E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5998 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.8344 | mm | 0.0433 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5999 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 16.83 | mm | 0.0673 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5998 | mm | 0.00841 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
