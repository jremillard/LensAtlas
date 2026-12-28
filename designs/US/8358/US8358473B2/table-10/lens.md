# Miniature camera lens, 4 elements, 3.33 mm, f/2.9

- lens: US8358473B2/table-10
- source: US8358473B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.9
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.33 mm at f/2.9, with a half field of
34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.45136 | 0.438 | 1.544 / 55.9 | element 1, asphere |
| 2 | -38.61 | 0.004 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | 2.64689 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.32146 | 0.527 | air | asphere |
| 6 | -2.14713 | 0.488 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.86978 | 0.541 | air | asphere |
| 8 | 1.15247 | 0.59 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.01295 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.367979 | 6.94373E-03 | -4.72389E-02 | 1.14364E-01 | -2.80084E-01 | 0 | 0 |
| 2 | -70.3192 | -7.62775E-02 | 2.39718E-01 | -7.12219E-01 | 5.21979E-01 | 0 | 0 |
| 4 | -35.998 | 6.0308E-02 | -1.64776E-02 | -1.4161E-02 | -1.61531E-01 | 0 | 0 |
| 5 | 1.90425 | -2.44677E-01 | 3.17974E-01 | -9.42666E-01 | 1.40655E+00 | -1.96482E+00 | 0 |
| 6 | -1.63603 | -3.11333E-01 | 1.9551E-01 | -4.61335E-01 | 1.34454E-01 | 7.96772E-01 | 0 |
| 7 | -0.00051997 | -4.59108E-01 | 6.05835E-01 | -7.60033E-01 | 4.03991E-01 | 0 | 0 |
| 8 | -4.71886 | -2.45437E-01 | 1.1192E-01 | -2.13107E-02 | 1.41859E-04 | 6.38335E-04 | -7.21936E-05 |
| 9 | -3.93956 | -1.52632E-01 | 6.81965E-02 | -2.57787E-02 | 6.48915E-03 | -1.01321E-03 | 7.8463E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.42 | mm | 0.131 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 33.08 | mm | 0.265 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
