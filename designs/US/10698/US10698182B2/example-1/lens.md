# Wide-angle lens, 10 elements, 16.495 mm, f/2.08

- lens: US10698182B2/example-1
- source: US10698182B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.495
- f_number: 2.08
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 16.495 mm at f/2.08, with a half field
of 45.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.99907 | 1 | 1.67877 / 60.17 | element 1 |
| 2 | 11.49414 | 6.999 | air |  |
| 3 | 333.42241 | 3 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -85.68371 | 4.7 | air | asphere |
| 5 | -82.57288 | 1.51 | 1.64769 / 33.79 | element 3 |
| 6 | 18.57497 | 4.155 | 1.883 / 39.22 | element 4 |
| 7 | -30.43151 | 4.514 | air |  |
| 8 | infinity | 3.615 | air | stop |
| 9 | -25.22876 | 2.4 | 1.9027 / 31 | element 5, asphere |
| 10 | -55.55537 | 0.324 | air | asphere |
| 11 | infinity | 5.254 | 1.6968 / 55.53 | element 6 |
| 12 | -10.52781 | 0.92 | 1.58144 / 40.75 | element 7 |
| 13 | 29.72386 | 4.804 | 1.7725 / 49.6 | element 8 |
| 14 | -15.99851 | 2.841 | air |  |
| 15 | -100.00002 | 0.54 | 1.74 / 28.3 | element 9 |
| 16 | 24.4062 | 6.18 | air |  |
| 17 | 72.322 | 2.1 | 1.755 / 52.32 | element 10 |
| 18 | -132.74874 | 11.052 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.9845228E-04 | -7.0632678E-04 | 3.7162599E-04 | -1.4109654E-04 | 4.358681E-05 | -1.0722602E-05 | 1.8668779E-06 |
| 4 | 0 | 0 | -2.5071534E-05 | 6.4393016E-05 | -3.0588465E-05 | 5.3225907E-06 | 3.3071162E-07 | -2.6368534E-07 |
| 9 | 0 | 2.5097885E-05 | 2.013996E-04 | -3.6576121E-05 | 2.0427918E-05 | -7.8228592E-07 | -2.6821772E-06 | 6.0706585E-07 |
| 10 | 0 | 3.5069803E-04 | 9.7584326E-05 | -1.4201324E-05 | 4.4695466E-05 | -1.0619361E-05 | -2.6833438E-06 | 1.2424808E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.9572054E-07 | 8.4643555E-09 | 6.7371574E-11 | 9.4300862E-11 | -3.0563065E-11 | 4.0239857E-12 | -3.1174946E-13 |
| 4 | 2.8351776E-08 | 2.7471827E-09 | -8.381318E-10 | 3.5983009E-11 | 7.4466144E-12 | -8.608843E-13 | -2.7974665E-15 |
| 9 | 1.0153684E-07 | -4.753517E-08 | -5.7018271E-10 | 1.9311524E-09 | -9.5624166E-11 | -4.0934456E-11 | 2.2550141E-12 |
| 10 | 5.7366241E-08 | -7.6047373E-08 | 2.8161896E-09 | 2.6351185E-09 | -2.0969545E-10 | -5.2943813E-11 | 5.6081474E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.4232554E-14 | -2.9366171E-16 | 0 | 0 |
| 4 | 4.4168709E-15 | -1.7606302E-16 | 0 | 0 |
| 9 | 4.6769733E-13 | 4.9096846E-14 | -1.9040656E-14 | 1.1056897E-15 |
| 10 | 5.6341172E-13 | -6.9224865E-14 | -2.6085299E-15 | 3.4742515E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.495 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.93 | mm | 0.0557 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
