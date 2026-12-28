# Miniature camera lens, 5 elements, 2.98 mm, f/2.4

- lens: US8514501B2/table-3
- source: US8514501B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.98 mm at f/2.4, with a half field
of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.52631 | 0.415 | 1.569 / 71.3 | element 1, asphere |
| 2 | -11.5008 | -0.007 | air | asphere |
| 3 | infinity | 0.115 | air | stop |
| 4 | -4.6479 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -10.8652 | 0.308 | air | asphere |
| 6 | -7.0594 | 0.232 | 1.64 / 23.3 | element 3, asphere |
| 7 | 6.5617 | 0.196 | air | asphere |
| 8 | -2.6525 | 0.709 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.6729 | 0.167 | air | asphere |
| 10 | 28.9855 | 0.37 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.81339 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.432 | 3.15386E-01 | -6.63323E-01 | 9.30139E-01 | -1.12399E+00 | 2.99139E-01 | 1.89625E-01 | 0 |
| 2 | 0.00000000000000116117 | -4.67422E-02 | -5.8286E-03 | -4.07333E-01 | 1.40894E+00 | -2.4912E+00 | 1.41639E+00 | 0 |
| 4 | -0.0000000000000000343536 | 8.75822E-02 | -1.78534E-01 | 9.52442E-01 | -3.67121E+00 | 5.14231E+00 | -4.51671E+00 | 0 |
| 5 | 0 | -6.45242E-02 | -4.39164E-01 | 1.28736E+00 | -4.01661E+00 | 2.92942E+00 | -1.14527E+00 | 0 |
| 6 | -0.00000000000000011189 | -7.69888E-01 | 6.62652E-01 | -4.62168E+00 | 1.12927E+01 | -9.85909E+00 | 0 | 0 |
| 7 | -30 | -4.87539E-01 | 9.30713E-01 | -3.2832E+00 | 7.951E+00 | -9.88916E+00 | 6.7089E+00 | -2.04553E+00 |
| 8 | -30 | -2.29811E-01 | 5.64587E-01 | -1.22642E+00 | 1.39849E+00 | -5.29424E-01 | -1.128E-01 | 0 |
| 9 | -3.35559 | -3.75257E-01 | 4.86086E-01 | -5.48381E-01 | 4.28415E-01 | -1.29982E-01 | 0 | 0 |
| 10 | 0 | -2.73248E-01 | 1.52933E-01 | -2.07499E-02 | -3.71683E-02 | 2.44296E-02 | -4.34176E-03 | 0 |
| 11 | -6.47886 | -2.137E-01 | 1.53245E-01 | -8.78075E-02 | 3.07795E-02 | -6.22466E-03 | 5.5855E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.88 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.47 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
