# Wide-angle lens, 10 elements, 16.764 mm, f/2.88

- lens: US10698182B2/example-7
- source: US10698182B2
- example: Example 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.764
- f_number: 2.88
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 16.764 mm at f/2.88, with a half field
of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.74586 | 1.2 | 1.72986 / 57.66 | element 1 |
| 2 | 11.49413 | 4.78 | air |  |
| 3 | 90.70235 | 1.8 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 85.26901 | 3.1 | air | asphere |
| 5 | -250.05626 | 1.51 | 1.62581 / 32.94 | element 3 |
| 6 | 12.73259 | 4 | 1.883 / 39.22 | element 4 |
| 7 | -39.30293 | 4.1 | air |  |
| 8 | infinity | 5.4 | air | stop |
| 9 | -21.43119 | 3.3 | 1.84887 / 40.12 | element 5, asphere |
| 10 | -22.12012 | 0.2 | air | asphere |
| 11 | infinity | 5.812 | 1.74341 / 53.66 | element 6 |
| 12 | -9.49327 | 0.78 | 1.63835 / 34.4 | element 7 |
| 13 | 82.54151 | 3.82 | 1.83481 / 42.74 | element 8 |
| 14 | -17.90546 | 2 | air |  |
| 15 | -42.43015 | 0.54 | 1.69895 / 30.13 | element 9 |
| 16 | 24.5534 | 5 | air |  |
| 17 | 397.0123 | 4.628 | 1.5168 / 64.2 | element 10 |
| 18 | -28.73855 | 11.009 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.4314232E-04 | -1.0866734E-03 | 5.8286992E-04 | -1.3844323E-04 | 4.781138E-07 | 6.4585381E-06 | -9.1052661E-07 |
| 4 | 0 | -4.7418193E-19 | -2.608351E-04 | 2.3732681E-04 | -7.8096152E-05 | 4.6630734E-06 | 3.3973858E-06 | -6.934343E-07 |
| 9 | 0 | 2.5097885E-05 | 3.7192302E-05 | -5.8673701E-05 | 3.4826099E-05 | -3.6453196E-06 | -2.6327059E-06 | 6.6716658E-07 |
| 10 | 0 | 3.5069803E-04 | -9.7348675E-05 | 9.9865623E-06 | 3.9555831E-05 | -1.0116189E-05 | -2.6086249E-06 | 1.2382931E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.243212E-08 | 2.8893888E-08 | -3.1502665E-10 | -3.8181914E-10 | 1.9908161E-11 | 2.318486E-12 | -1.7669813E-13 |
| 4 | -3.390617E-08 | 2.047111E-08 | -7.3622776E-10 | -2.6781455E-10 | 2.0003916E-11 | 1.5809712E-12 | -1.6319822E-13 |
| 9 | 1.0734243E-07 | -4.8492306E-08 | -9.4753935E-10 | 1.897733E-09 | -9.0219305E-11 | -3.9883829E-11 | 2.5205905E-12 |
| 10 | 5.5635157E-08 | -7.5779769E-08 | 2.8068296E-09 | 2.6351799E-09 | -2.1020853E-10 | -5.3032672E-11 | 5.6155232E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -5.2199826E-15 | 4.9830984E-16 | 0 | 0 |
| 4 | -3.1563694E-15 | 4.3785858E-16 | 0 | 0 |
| 9 | 4.9232261E-13 | 5.3923941E-14 | -2.5590872E-14 | 1.7491022E-15 |
| 10 | 5.6465242E-13 | -6.8541145E-14 | -2.6186903E-15 | 3.357185E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.764 | mm | 0.0671 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.89 | mm | 0.0556 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
