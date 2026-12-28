# Wide-angle lens, 5 elements, 2.788 mm, f/1.8

- lens: US12044847B2/table-14
- source: US12044847B2
- example: Table 14, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.788
- f_number: 1.8
- half_field_deg: 101
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD from the patent "Movable carrier
auxiliary system and vehicle auxiliary system". It has 5 elements and 8 aspheric surfaces. The focal
length is 2.788 mm at f/1.8, with a half field of 101 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.84219 | 6.117399 | 1.497 / 81.61 | element 1 |
| 2 | 12.62555 | 5.924382 | air |  |
| 3 | -37.0327 | 3.429817 | 1.565 / 54.5 | element 2, asphere |
| 4 | 5.88556 | 5.305191 | air | asphere |
| 5 | 17.99395 | 14.79391 | 1.565 / 58 | element 3, asphere |
| 6 | -5.76903 | -0.4855 | air | asphere |
| 7 | infinity | 0.535498 | air | stop |
| 8 | 8.19404 | 4.011739 | 1.565 / 58 | element 4, asphere |
| 9 | -3.84363 | 0.050366 | air | asphere |
| 10 | -4.34991 | 2.088275 | 1.661 / 20.4 | element 5, asphere |
| 11 | 16.6609 | 0.6 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.13 |  |
| 13 | infinity | 3.254927 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.131249 | 3.99823E-05 | 9.03636E-08 | 1.91025E-09 | -1.18567E-11 |
| 4 | -0.069541 | -8.55712E-04 | -1.96175E-06 | -1.39344E-08 | -4.1709E-09 |
| 5 | -0.324555 | -9.07093E-04 | -1.02465E-05 | -8.18157E-08 | -2.42621E-09 |
| 6 | 0.009216 | 8.80963E-04 | 3.14497E-05 | -3.15863E-06 | 1.44613E-07 |
| 8 | -0.292346 | -1.02138E-03 | -1.18559E-04 | 1.34404E-05 | -2.80681E-06 |
| 9 | -0.18604 | 4.33629E-03 | -2.91588E-04 | 9.11419E-06 | 1.28365E-07 |
| 10 | -6.17195 | 1.58379E-03 | -1.81549E-04 | -1.18213E-05 | 1.92716E-06 |
| 11 | 27.541383 | 7.56932E-03 | -7.83858E-04 | 4.7912E-05 | -1.73591E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7883 | mm | 0.0112 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -31.322 | mm | 0.251 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.70843 | mm | 0.0697 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.94787 | mm | 0.0796 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.24898 | mm | 0.042 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.97515 | mm | 0.0398 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Image height 4 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -5.01982): focal length evidently computed at 555 nm,
  the printed index 1.661 (Abbe 20.4) is the d-line value (calc -5.02 vs -4.975).
