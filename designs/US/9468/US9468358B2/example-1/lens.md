# Wide-angle lens, 3 elements, 1.008 mm, f/4

- lens: US9468358B2/example-1
- source: US9468358B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.008
- f_number: 4
- half_field_deg: 56.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 3 elements and 4 aspheric surfaces. The focal length is 1.008 mm at f/4, with a
half field of 56.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5242 | 1.864 / 40.58 | element 1 |
| 2 | 0.6751 | 0.3728 | air | asphere |
| 3 | infinity | 0.0459 | air | stop |
| 4 | 5.947 | 0.6553 | 1.53112 / 55.37 | element 2, asphere |
| 5 | -0.7419 | 0.131 | air | asphere |
| 6 | 2.7243 | 0.5766 | 1.53389 / 55.96 | element 3, asphere |
| 7 | -3.1024 | 1.1899 | air |  |
| 8 | infinity | 0.9174 | 1.51633 / 64.14 |  |
| 9 | infinity | -0.058683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.2741306E-04 | 2.5607857E-01 | 3.2402306E-01 | 3.1244436E+00 | 6.0098209E+01 | -4.1277419E+02 | 1.3567278E+03 |
| 4 | 0 | 1.3281454E-02 | -4.88844E-01 | 1.886401E+00 | -4.1730402E+00 | 1.7797155E+01 | -2.5998965E+02 | 2.0997277E+03 |
| 5 | -0.68446242 | -1.4050063E-02 | 3.3490303E-01 | -1.5969946E+01 | 1.3362247E+02 | -5.142276E+02 | 6.3781099E+02 | 1.2645963E+03 |
| 6 | 5.6843897 | -1.9719488E-03 | -2.1505182E-01 | -4.1862966E+00 | 3.1601343E+01 | -7.8199979E+01 | -6.6395949E+01 | 7.4213336E+02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -1.7084266E+03 | -2.7754872E+03 | -1.0708297E+04 | 1.7182662E+05 | -6.1436374E+05 | 9.7689717E+05 | -6.0704449E+05 |
| 4 | -1.0704213E+04 | 4.0364632E+04 | -1.8619877E+05 | 1.1106786E+06 | -4.7581643E+06 | 1.1032494E+07 | -1.0495234E+07 |
| 5 | -3.686589E+03 | 9.3315829E+03 | -7.1411988E+04 | 2.4018221E+05 | -3.5281983E+05 | 2.1889075E+05 | -3.6297682E+04 |
| 6 | -1.2538245E+03 | -1.2940128E+01 | 1.4740088E+03 | -6.6566598E+00 | -7.9482538E+02 | -1.5227731E+03 | 1.5991612E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.008 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.781 | mm | 0.00625 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.736 | mm | 0.00694 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
