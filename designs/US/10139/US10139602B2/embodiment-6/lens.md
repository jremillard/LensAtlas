# Wide-angle lens, 5 elements, 2.16 mm, f/1.8

- lens: US10139602B2/embodiment-6
- source: US10139602B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 1.8
- half_field_deg: 101
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system for electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.16 mm at f/1.8, with a half field of 101 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.278844 | 1.302 | 1.67 / 47.23 | element 1, asphere |
| 2 | 14.11402565 | 6.179 | air | asphere |
| 3 | -33.86571769 | 3.356 | 1.497 / 81.61 | element 2, asphere |
| 4 | 9.241205415 | 13.26 | air | asphere |
| 5 | -2641.119677 | 10.505 | 1.583 / 46.42 | element 3, asphere |
| 6 | -9.093943033 | 4.686 | air | asphere |
| 7 | infinity | -0.416 | air | stop |
| 8 | 6.049021861 | 4.776 | 1.497 / 81.61 | element 4, asphere |
| 9 | -3.60534441 | 0.05 | air | asphere |
| 10 | -14.87560582 | 3.579 | 2.003 / 19.32 | element 5, asphere |
| 11 | 9.234852756 | 1 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.13 |  |
| 13 | infinity | 1.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -25.62329 | 9.454571E-06 | -2.277328E-09 | -4.803051E-12 | 2.680735E-14 |
| 2 | -0.02912499 | -1.947716E-04 | 3.58133E-07 | -5.528581E-10 | 1.004727E-13 |
| 3 | 0.009104763 | 4.091135E-05 | 7.997316E-08 | -1.72452E-10 | -2.377498E-12 |
| 4 | -0.06551761 | 2.656742E-04 | -1.549762E-07 | -2.460257E-08 | -3.635759E-10 |
| 5 | 50 | -1.123925E-04 | 2.032107E-06 | 6.961213E-08 | -8.914927E-10 |
| 6 | 0.4490326 | 1.012906E-03 | -1.138757E-05 | 5.303658E-07 | -4.837663E-09 |
| 8 | -0.03323211 | 1.727857E-03 | -9.12343E-05 | 1.55186E-05 | -2.644098E-06 |
| 9 | -0.05999736 | 6.082862E-03 | -7.325175E-04 | 7.183998E-05 | -2.535877E-06 |
| 10 | 10.25271 | -3.299718E-03 | -5.339838E-04 | 1.343448E-05 | -1.928414E-06 |
| 11 | -33.57327 | 1.472096E-03 | -4.207138E-04 | 3.45119E-05 | -8.780471E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1598 | mm | 0.00864 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.282 | mm | 0.178 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.207 | mm | 0.114 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.577 | mm | 0.125 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.428 | mm | 0.0434 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.239 | mm | 0.0419 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.28761): printed focal lengths are computed at the
  555 nm reference wavelength; the table's high-dispersion index is a d-line value.
