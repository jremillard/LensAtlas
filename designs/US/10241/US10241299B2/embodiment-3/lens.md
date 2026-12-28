# Miniature camera lens, 4 elements, 1.286 mm, f/2

- lens: US10241299B2/embodiment-3
- source: US10241299B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.286
- f_number: 2
- half_field_deg: 37.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.286 mm at
f/2, with a half field of 37.52 degrees.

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
- Half field: 37.5222 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.868009978 | 0.215 | 1.642 / 22.46 | element 1, asphere |
| 2 | 0.707624917 | 0.053 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 0.567584804 | 0.333 | 1.544 / 55.96 | element 2, asphere |
| 5 | -5.414461091 | 0.147 | air | asphere |
| 6 | -0.48514482 | 0.181 | 1.642 / 22.46 | element 3, asphere |
| 7 | -1.125341151 | 0.043 | air | asphere |
| 8 | 0.357017786 | 0.214 | 1.544 / 55.96 | element 4, asphere |
| 9 | 0.424171789 | 0.112 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.13 |  |
| 11 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.011046 | -1.584874E+00 | -3.493302E+00 | 8.527035E+01 | -1.705693E+03 | 1.353453E+04 | -4.907557E+04 | 4.929382E+04 |
| 2 | 0.8496212 | -1.575769E+00 | -1.438603E+02 | 7.439546E+03 | -2.145369E+05 | 3.644107E+06 | -3.623565E+07 | 1.951413E+08 |
| 4 | -0.1996345 | -2.453892E+00 | 5.114119E+01 | -1.753944E+03 | 3.387635E+04 | -3.947436E+05 | 2.656989E+06 | -9.396008E+06 |
| 5 | 9.323232 | 1.750966E+00 | -1.383566E+02 | 3.509504E+03 | -6.043741E+04 | 6.521775E+05 | -4.439233E+06 | 1.88562E+07 |
| 6 | -14.27646 | -5.779057E+00 | -5.949332E+01 | 3.383935E+03 | -7.392323E+04 | 9.187637E+05 | -6.58808E+06 | 2.724978E+07 |
| 7 | -0.3467853 | -8.789686E+00 | 1.389542E+02 | -1.971735E+03 | 2.545067E+04 | -2.453477E+05 | 1.639636E+06 | -6.812768E+06 |
| 8 | -5.311763 | -6.561907E+00 | 7.882206E+01 | -1.393133E+03 | 1.716961E+04 | -1.318552E+05 | 6.270865E+05 | -1.800257E+06 |
| 9 | -1.493089 | -5.011269E+00 | 7.583999E+00 | 7.209405E+01 | -5.373251E+02 | 1.451806E+03 | -9.362089E+02 | -3.674457E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -4.394361E+08 | 0 |
| 4 | 1.333982E+07 | 0 |
| 5 | -4.505254E+07 | 4.460779E+07 |
| 6 | -6.078502E+07 | 5.675468E+07 |
| 7 | 1.547528E+07 | -1.465264E+07 |
| 8 | 2.861914E+06 | -1.938389E+06 |
| 9 | 8.300123E+03 | -5.263455E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2859 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.498 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.959 | mm | 0.00767 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.482 | mm | 0.0119 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.944 | mm | 0.0156 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
