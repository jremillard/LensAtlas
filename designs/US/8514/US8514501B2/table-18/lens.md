# Miniature camera lens, 5 elements, 3.31 mm, f/3

- lens: US8514501B2/table-18
- source: US8514501B2
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 3
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.31 mm at f/3, with a half field of
33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.31085 | 0.442 | 1.514 / 56.8 | element 1, asphere |
| 2 | -4.0762 | -0.02 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | -2.446 | 0.245 | 1.64 / 23.3 | element 2, asphere |
| 5 | -10.101 | 0.34 | air | asphere |
| 6 | -14.0617 | 0.283 | 1.633 / 23.4 | element 3, asphere |
| 7 | 11.1894 | 0.295 | air | asphere |
| 8 | -1.85574 | 0.55 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.76259 | 0.255 | air | asphere |
| 10 | -7.2758 | 0.413 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.09693 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.77105 | 4.38208E-01 | -8.89115E-01 | 1.37276E+00 | -1.90471E+00 | 2.99002E-01 | 1.8933E-01 | 0 |
| 2 | -11.3116 | -4.53144E-02 | 2.16E-02 | -6.74127E-01 | 1.48864E+00 | -2.49119E+00 | 1.4164E+00 | 0 |
| 4 | -3.74458 | 7.02633E-02 | 1.79622E-01 | -3.04547E-01 | -1.15662E+00 | 5.14232E+00 | -4.5167E+00 | 0 |
| 5 | 0.00000000000000355924 | -7.16653E-02 | 7.52481E-02 | 3.40572E-01 | -2.23739E+00 | 2.91541E+00 | -1.14526E+00 | 0 |
| 6 | -1.05604 | -7.23848E-01 | 8.64379E-01 | -4.1633E+00 | 1.07077E+01 | -9.84271E+00 | 0 | 0 |
| 7 | -27.0479 | -5.30665E-01 | 1.01036E+00 | -3.25401E+00 | 7.90551E+00 | -9.77023E+00 | 6.63087E+00 | -2.13177E+00 |
| 8 | -6.39098 | -2.93797E-01 | 3.74082E-01 | -1.23422E+00 | 1.63687E+00 | -3.35134E-01 | -2.92172E-01 | 0 |
| 9 | -3.21139 | -3.95754E-01 | 4.62806E-01 | -6.27331E-01 | 4.1472E-01 | -5.9552E-02 | 0 | 0 |
| 10 | -26.0822 | -2.92312E-01 | 1.4548E-01 | -2.20558E-02 | -3.67585E-02 | 2.48943E-02 | -3.86527E-03 | 0 |
| 11 | -7.72773 | -2.18602E-01 | 1.56041E-01 | -8.89911E-02 | 3.07823E-02 | -6.03298E-03 | 5.00638E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.11 | mm | 0.0409 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.8 | mm | 0.0784 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
