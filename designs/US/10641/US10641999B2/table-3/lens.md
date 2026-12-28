# Wide-angle lens, 6 elements, 1.57 mm, f/2.4

- lens: US10641999B2/table-3
- source: US10641999B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.57 mm at f/2.4, with a half field
of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.39876 | 0.351 | 1.5352 / 56.12 | element 1, asphere |
| 2 | 2.32065 | 0.426 | air | asphere |
| 3 | -17.3006 | 0.286 | 1.6397 / 23.53 | element 2, asphere |
| 4 | -5.05831 | 0.033 | air | asphere |
| 5 | infinity | 0.07 | air | stop in the patent, stop |
| 6 | 4.26982 | 0.422 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -1.18175 | 0.167 | air | 6 in the patent, asphere |
| 8 | -1.38123 | 0.235 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 34.21368 | 0.039 | air | 8 in the patent, asphere |
| 10 | -11.4636 | 0.587 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -0.50698 | 0.045 | air | 10 in the patent, asphere |
| 12 | 1.55734 | 0.331 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.44118 | 0.6 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.238 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.361 | 2.484E-01 | -8.3927E-02 | 1.3938E-02 | 2.0131E-03 | 0 | 0 | 0 |
| 2 | 6.4521 | 3.4014E-01 | 2.2233E-01 | -8.0855E-01 | -2.6679E-02 | 0 | 0 | 0 |
| 3 | 0 | -9.8391E-02 | -7.3417E-01 | 1.2017E+00 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.1027E-01 | -6.9695E-01 | 1.8289E+00 | 0 | 0 | 0 | 0 |
| 6 | -39.804 | -2.8138E-01 | -1.9034E+00 | -1.2616E+00 | 2.5095E+01 | -1.8255E+02 | -1.3876E+03 | 8.811E+03 |
| 7 | 1.9845 | -2.9328E-01 | -1.4982E+00 | 2.0494E+00 | 4.5224E+00 | -1.9805E+01 | -1.3739E+02 | 4.5382E+02 |
| 8 | -0.70961 | -3.8461E-01 | -6.04E-01 | 2.054E+00 | 5.246E+00 | 1.0188E+00 | -1.6181E+01 | -3.0798E+00 |
| 9 | 0 | -1.481E-01 | 1.1124E-01 | 1.2859E-02 | 1.473E-01 | 0 | 0 | 0 |
| 10 | 0 | 1.2312E-01 | -1.1914E-01 | -3.1505E-02 | 2.4583E-01 | 0 | 0 | 0 |
| 11 | -3.3504 | -3.014E-01 | 2.4149E-01 | 1.8239E-01 | 1.1863E-01 | 7.8022E-02 | 5.9354E-03 | -1.5332E-01 |
| 12 | -3.8693 | -2.6423E-01 | -8.2691E-03 | 1.8736E-02 | 8.9028E-03 | -2.8955E-04 | -1.9826E-03 | 2.5736E-03 |
| 13 | -4.325 | -1.3635E-01 | 3.5501E-02 | -5.0654E-03 | -8.9013E-04 | -4.4172E-04 | -1.4648E-05 | 8.4076E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.474 | mm | 0.0518 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.074 | mm | 0.0886 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.749 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.034 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.957 | mm | 0.00766 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.283 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 1.814 | mm | 0.0363 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
