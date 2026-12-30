# Wide-angle lens, 6 elements, 3.226 mm, f/2.4

- lens: US9606326B2/embodiment-4
- source: US9606326B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.226
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.226 mm at
f/2.4, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0506 | air | stop |
| 2 | 2.7629 | 0.3452 | 1.565 / 58 | element 1, asphere |
| 3 | 10.3213 | 0.4103 | air | asphere |
| 4 | 18.128 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.7764 | 0.05 | air | asphere |
| 6 | 4.2339 | 0.6831 | 1.565 / 58 | element 3, asphere |
| 7 | 11.9135 | 0.2425 | air | asphere |
| 8 | -9.2544 | 1.0859 | 1.565 / 58 | element 4, asphere |
| 9 | -0.912 | 0.05 | air | asphere |
| 10 | -1.5115 | 0.372 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.7194 | 0.05 | air | asphere |
| 12 | 1.5141 | 0.392 | 1.583 / 30.2 | element 6, asphere |
| 13 | 0.6274 | 1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1819 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 2.578127 | -3.76949E-02 | -1.67174E-02 | -2.78799E-02 | -2.50835E-02 | 0 | 0 |
| 3 | 7.020191 | -4.75665E-02 | -5.20253E-02 | 1.33716E-02 | -6.6392E-02 | 0 | 0 |
| 4 | 50 | -7.33704E-02 | -9.76E-02 | 6.97754E-02 | -7.72699E-02 | 0 | 0 |
| 5 | -25.742284 | -6.76791E-02 | 9.24872E-03 | -1.97034E-02 | 5.09636E-03 | 0 | 0 |
| 6 | -47.120764 | -2.90355E-02 | 2.27382E-02 | -6.66589E-03 | 7.55826E-04 | 0 | 0 |
| 7 | -24.90664 | -2.95349E-02 | -1.19767E-02 | -2.37353E-03 | -4.41275E-04 | 0 | 0 |
| 8 | -50 | 1.38112E-02 | -1.38431E-02 | -1.2152E-02 | 1.15221E-03 | 0 | 0 |
| 9 | -2.122558 | 3.61266E-02 | -3.17102E-02 | 3.13942E-03 | 1.41402E-04 | 0 | 0 |
| 10 | -0.481508 | 1.49566E-02 | 8.28136E-03 | -7.80129E-03 | 2.45859E-03 | 6.6035E-04 | -4.28428E-04 |
| 11 | -0.490325 | -1.21327E-02 | 1.08669E-02 | 1.50118E-03 | -9.91356E-04 | -1.15712E-04 | 5.46719E-05 |
| 12 | -17.26998 | -5.59544E-02 | 8.34136E-03 | -1.64227E-03 | -4.42214E-04 | 2.5079E-04 | -2.73237E-05 |
| 13 | -3.348543 | -4.19252E-02 | 8.09734E-03 | -9.76755E-04 | 4.21678E-05 | 2.02274E-06 | -1.93157E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2261 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.5693 | mm | 0.0526 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.0452 | mm | 0.0804 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.2632 | mm | 0.0901 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7102 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -65.1848 | mm | 0.521 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.1947 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 9, 10,
  11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
