# Wide-angle lens, 6 elements, 1.89 mm, f/2.25

- lens: US10564394B2/example-3
- source: US10564394B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 2.25
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 1.89 mm at f/2.25, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1984.021 | 0.538 | 1.5348 / 55.66 | element 1, asphere |
| 2 | 1.962 | 0.629 | air | asphere |
| 3 | infinity | -0.043 | air | stop |
| 4 | 1.754 | 0.584 | 1.5443 / 55.86 | element 2, asphere |
| 5 | -2.754 | 0.096 | air | asphere |
| 6 | -177.042 | 0.21 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 6.45 | 0.11 | air | asphere |
| 8 | -11.527 | 0.645 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -0.666 | 0.035 | air | asphere |
| 10 | -2.64 | 0.31 | 1.6391 / 23.25 | element 5, asphere |
| 11 | 15.473 | 0.149 | air | asphere |
| 12 | 1.966 | 0.398 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 0.773 | 0.29 | air | asphere |
| 14 | infinity | 0.145 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.43539E-01 | -8.83772E-02 | 4.82799E-02 | -1.64677E-02 | 2.28611E-03 | 0 | 0 |
| 2 | 0 | 3.90095E-01 | -2.67894E-01 | 6.80042E-01 | -3.79474E-01 | 0 | 0 | 0 |
| 4 | 0 | 4.33654E-03 | -6.41647E-01 | 1.97997E+00 | -6.3576E+00 | 0 | 0 | 0 |
| 5 | 0 | -6.46283E-01 | 9.17502E-01 | -2.45505E+00 | 6.3585E-01 | 0 | 0 | 0 |
| 6 | 0 | -8.26642E-01 | 4.96005E-01 | 1.25283E+00 | -7.75115E+00 | 1.0542E+01 | 0 | 0 |
| 7 | 0 | -3.86847E-01 | 8.88156E-01 | -1.51335E+00 | 9.44637E-01 | 1.967E-01 | 0 | 0 |
| 8 | 0 | -2.55928E-01 | 1.76492E+00 | -4.22142E+00 | 5.51485E+00 | -4.10168E+00 | 1.20191E+00 | 0 |
| 9 | -3.16023 | -2.54785E-01 | 6.34072E-01 | -1.33848E-01 | -2.34264E+00 | 5.71799E+00 | -5.45873E+00 | 1.87436E+00 |
| 10 | 0 | 5.56199E-01 | -6.12178E-01 | 1.08046E-01 | 1.71282E-01 | -1.20888E-01 | 2.84071E-02 | -4.72685E-03 |
| 11 | 0 | 4.16255E-01 | -5.72207E-01 | 3.38187E-01 | -8.46553E-02 | -6.23633E-03 | 8.00436E-03 | -1.26107E-03 |
| 12 | 0 | -1.72099E-01 | -5.6364E-03 | -3.18739E-03 | 4.51248E-02 | -3.21187E-02 | 8.8435E-03 | -8.93978E-04 |
| 13 | -4.65433 | -1.25077E-01 | 6.58266E-02 | -4.2103E-02 | 1.62408E-02 | -2.8827E-03 | 8.1554E-05 | 2.32413E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.56 | mm | 0.0765 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.29 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.28 | mm | 0.0456 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
