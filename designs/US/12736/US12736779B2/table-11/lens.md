# Wide-angle lens, 8 elements, 6.231 mm

- lens: US12736779B2/table-11
- source: US12736779B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.231
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.231 mm, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 4.317 | 2.903 | air |  |
| 3 | -802.372 | 3 | 1.6561 / 21.24 | element 2, asphere |
| 4 | -11.376 | -0.234 | air | asphere |
| 5 | infinity | 1.446 | air | stop |
| 6 | 22.273 | 3 | 1.7421 / 49.25 | element 3, asphere |
| 7 | -7.372 | 0.5 | air | asphere |
| 8 | -11.534 | 1.01 | 1.6561 / 21.24 | element 4, asphere |
| 9 | 16.572 | 0.103 | air | asphere |
| 10 | 100 | 3 | 1.5365 / 56.5 | element 5, asphere |
| 11 | -7.206 | 0.105 | air | asphere |
| 12 | 9.482 | 1.536 | 1.6561 / 21.24 | element 6, asphere |
| 13 | 4.939 | 0.793 | air | asphere |
| 14 | 29.726 | 2.925 | 1.5365 / 56.5 | element 7, asphere |
| 15 | -10.189 | 0.139 | air | asphere |
| 16 | 52.655 | 3 | 1.5365 / 56.5 | element 8, asphere |
| 17 | 30.592 | 0.8 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.17 |  |
| 19 | infinity | 2.9 | air |  |
| 20 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.252E-05 | -1.403E-05 | 1.828E-06 | -4.426E-08 |
| 4 | 0 | 7.289E-05 | -1.41E-05 | 1.82E-06 | -6.845E-08 |
| 6 | 0 | -3.556E-04 | 1.563E-05 | -8.294E-08 | -6.856E-10 |
| 7 | 0 | 1.31E-03 | -8.12E-05 | 3.291E-06 | -4.124E-08 |
| 8 | 0 | 1.037E-03 | -1.184E-04 | 5.996E-06 | -1.127E-07 |
| 9 | 0 | 5.55E-04 | -1.132E-05 | 2.727E-07 | -2.295E-08 |
| 10 | 0 | 4.008E-03 | -1.155E-04 | 1.231E-06 | 1.676E-08 |
| 11 | 0 | 3.27E-03 | -1.13E-04 | 3.627E-06 | -3.107E-08 |
| 12 | 0 | -4.081E-03 | 1.417E-04 | 3.883E-07 | -8.635E-08 |
| 13 | 0 | -6.718E-03 | 3.487E-04 | -1.491E-05 | 5.784E-07 |
| 14 | 0 | 2.009E-03 | -1.31E-04 | 7.935E-06 | -2.08E-07 |
| 15 | 0 | 2.177E-03 | -5.898E-05 | 3.791E-06 | -1.061E-07 |
| 16 | 0 | 1.531E-04 | -3.789E-05 | 3.093E-06 | -8.165E-08 |
| 17 | 0 | -1.412E-03 | 2.123E-05 | -4.607E-07 | -2.773E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2309 | mm | 0.0249 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.8618 | mm | 0.0469 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.5618 | mm | 0.14 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.7999 | mm | 0.0624 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.2199 | mm | 0.0818 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.6523 | mm | 0.101 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.1419 | mm | 0.145 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.5151 | mm | 0.116 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -142.8691 | mm | 1.14 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
