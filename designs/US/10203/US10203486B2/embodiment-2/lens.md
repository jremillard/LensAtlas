# Wide-angle lens, 6 elements, 3.313 mm, f/1.8

- lens: US10203486B2/embodiment-2
- source: US10203486B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.313
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.313 mm at
f/1.8, with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.89435482 | 1.067 | 1.544 / 55.96 | element 1, asphere |
| 2 | 3.536846759 | 6.183 | air | asphere |
| 3 | -43.4355569 | 7.483 | 1.643 / 22.47 | element 2, asphere |
| 4 | -35.6925537 | 0.533 | air | asphere |
| 5 | 35.24188597 | 9.773 | 1.584 / 29.89 | element 3, asphere |
| 6 | -44.58603118 | 0.533 | air | asphere |
| 7 | infinity | 0.533 | air | stop |
| 8 | 6.13146254 | 3.304 | 1.544 / 55.96 | element 4, asphere |
| 9 | -8.750229908 | 0.533 | air | asphere |
| 10 | -17.88040136 | 1.067 | 1.643 / 22.47 | element 5, asphere |
| 11 | 4.410244634 | 0.572 | air | asphere |
| 12 | 4.521075904 | 3.508 | 1.544 / 55.96 | element 6, asphere |
| 13 | -17.75726384 | 3.181 | air | asphere |
| 14 | infinity | 1.067 | 1.517 / 64.13 |  |
| 15 | infinity | 1.067 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -52.18043 | 2.010426E-04 | -2.532388E-06 | 1.02878E-08 | 0 |
| 2 | -0.6827794 | 1.386718E-04 | 2.948827E-06 | 9.591905E-07 | 0 |
| 3 | -88.86487 | -6.863853E-04 | -8.092279E-06 | 6.270167E-07 | -1.934429E-08 |
| 4 | 39.84248 | 1.645713E-03 | -9.016161E-05 | 2.976894E-06 | -4.208639E-08 |
| 5 | -90 | 2.597662E-03 | -1.224332E-04 | 4.017008E-06 | -6.302516E-08 |
| 6 | -90 | -2.219423E-04 | 4.045413E-05 | -9.774673E-07 | 5.355415E-08 |
| 8 | -0.2661168 | -1.288305E-03 | 1.269244E-05 | -3.319778E-06 | -4.200511E-08 |
| 9 | -1.767101 | -2.061187E-03 | 7.217793E-06 | 5.387666E-06 | -2.896554E-07 |
| 10 | -71.19537 | -5.784411E-03 | 2.915645E-04 | 3.189034E-06 | -3.820214E-07 |
| 11 | -0.8611702 | -5.232599E-03 | 2.465737E-04 | -1.615638E-06 | -2.374182E-07 |
| 12 | -0.573599 | -2.492683E-03 | 6.955428E-05 | 4.588932E-07 | -1.247586E-08 |
| 13 | 10.60903 | 5.013174E-04 | 9.592629E-05 | -5.290801E-06 | 3.128857E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.313 | mm | 0.0133 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 224.05 | mm | 1.79 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.098 | mm | 0.281 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.168 | mm | 0.0573 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.362 | mm | 0.0429 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.991 | mm | 0.0559 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 225.936): printed 224.05 is at the 555 nm reference
  wavelength; the table's d-line index gives 225.94.
