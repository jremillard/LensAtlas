# Zoom lens, 15 elements, 4.797 to 95.933 mm, f/2.88 to 4.42

- lens: US7679837B2/example-3
- source: US7679837B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.797 to 95.933
- f_number: 2.88 to 4.42
- half_field_deg: 38.4 to 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, image pickup device,
and digital apparatus". It has 15 elements and 6 aspheric surfaces. The focal length is 4.797 to
95.933 mm at f/2.88 to 4.42, with a half field of 38.4 to 2.09 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.797 | 2.88 | 38.3975 | 1.017 | 24.148 | 2.921 | 2.272 | 0.601792 |
| 2 | 21.441 | 4.384 | 9.367 | 15.739 | 3.836 | 20.875 | 12.456 | 0.60445 |
| 3 | 95.933 | 4.422 | 2.089 | 51.964 | 2 | 19.869 | 5.816 | 0.605241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.043 | 1.6 | 1.8061 / 40.7 | element 1 |
| 2 | 40.392 | 6.327 | 1.497 / 81.6 | element 2 |
| 3 | -331.403 | 0.511 | air |  |
| 4 | 40.706 | 4.986 | 1.48749 / 70.5 | element 3 |
| 5 | 772.213 | d5 | air |  |
| 6 | 47.222 | 1.001 | 1.84666 / 23.8 | element 4 |
| 7 | 9.822 | 2.858 | air |  |
| 8 | 35.262 | 1.008 | 1.81359 / 25.7 | element 5 |
| 9 | 14.887 | 3.127 | air | asphere |
| 10 | -15.29 | 1.356 | 1.58913 / 61.2 | element 6 |
| 11 | 12.374 | 3.431 | 1.84666 / 23.8 | element 7 |
| 12 | -20.372 | 1.904 | air |  |
| 13 | -10.2 | 0.823 | 1.62041 / 60.4 | element 8 |
| 14 | -37.16 | d14 | air |  |
| 15 | infinity | 1.3 | air | stop |
| 16 | 8.816 | 5.447 | 1.58913 / 61.2 | element 9, asphere |
| 17 | -92.48 | 0.311 | air |  |
| 18 | 21.242 | 3.832 | 1.497 / 81.6 | element 10 |
| 19 | -7.998 | 3.69 | 1.90366 / 31.3 | element 11 |
| 20 | -81.953 | 2.23 | air |  |
| 21 | 22.001 | 1.214 | 1.53048 / 55.7 | element 12, asphere |
| 22 | 17.485 | d22 | air | asphere |
| 23 | 28.12 | 2.378 | 1.5168 / 64.2 | element 13 |
| 24 | -16.094 | 1.358 | 1.92286 / 20.9 | element 14 |
| 25 | -21.692 | d25 | air |  |
| 26 | -12.169 | 2.371 | 1.6028 / 28.3 | element 15, asphere |
| 27 | -13.01 | 0.376 | air | asphere |
| 28 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.1 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -4.1296E-05 | 2.1411E-08 | 5.3737E-09 | -1.2983E-10 |
| 16 | 0 | -4.8761E-05 | 1.9174E-07 | -1.177E-08 | 2.1841E-10 |
| 21 | 0 | -1.4137E-03 | -2.1858E-05 | -2.2985E-07 | 1.1814E-08 |
| 22 | 0 | -1.0946E-03 | -1.8655E-05 | 3.7243E-07 | 5.6586E-09 |
| 26 | 0 | 6.6053E-05 | 4.0325E-05 | -2.9779E-06 | 5.3581E-08 |
| 27 | 0 | 9.1371E-04 | 5.0036E-07 | -1.9752E-06 | 3.2864E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.797 | mm | 0.0192 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3975 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 21.441 | mm | 0.0858 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.367 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 95.933 | mm | 0.384 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.089 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
