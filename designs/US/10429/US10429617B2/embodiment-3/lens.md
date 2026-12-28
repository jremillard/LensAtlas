# Wide-angle lens, 7 elements, 1.683 mm, f/1.6

- lens: US10429617B2/embodiment-3
- source: US10429617B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.683
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 1.683 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.92775348 | 5.416 | 1.544 / 55.96 | element 1, asphere |
| 2 | 3.42459803 | 27.666 | air | asphere |
| 3 | -26.19092279 | 15.434 | 1.643 / 22.47 | element 2, asphere |
| 4 | -13.47344611 | 4.662 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 9.8945363 | 2.997 | 1.535 / 56.27 | element 3, asphere |
| 7 | -6.259091598 | 0.611 | air | asphere |
| 8 | -8.47870195 | 0.684 | 1.643 / 22.47 | element 4, asphere |
| 9 | 8.114529866 | 0.257 | air | asphere |
| 10 | 12.99542944 | 2.738 | 1.544 / 55.96 | element 5, asphere |
| 11 | -5.496560088 | 0.201 | air | asphere |
| 12 | -751.0405089 | 2.411 | 1.544 / 55.96 | element 6, asphere |
| 13 | -5.333336498 | 0.076 | air | asphere |
| 14 | -6.930388612 | 0.629 | 1.643 / 22.47 | element 7, asphere |
| 15 | 30.59020079 | 1.733 | air | asphere |
| 16 | infinity | 1.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.83672 | 4.167888E-06 | -8.449719E-09 | 5.020418E-12 | -9.898266E-16 | 0 | 0 |
| 2 | -0.8853498 | -6.780155E-04 | 1.897896E-05 | -2.541926E-07 | 1.240046E-09 | -1.022898E-15 | -4.220308E-25 |
| 3 | 0 | -3.430706E-05 | 7.056856E-08 | 8.159797E-10 | 8.570506E-12 | -5.166425E-14 | -5.484024E-23 |
| 4 | -1.255837 | 1.843762E-04 | -1.785959E-06 | 1.948013E-08 | -4.445057E-11 | 1.040584E-13 | -4.51977E-25 |
| 6 | 0 | -2.066576E-04 | -1.540397E-04 | 1.40846E-05 | -2.741701E-06 | -1.922407E-18 | -3.749878E-25 |
| 7 | 0 | 2.02525E-04 | -4.016647E-04 | 2.41262E-05 | -1.115654E-06 | -4.541726E-18 | -3.748189E-25 |
| 8 | 0 | -3.352201E-03 | -2.160954E-04 | 2.42458E-05 | 1.382826E-08 | 4.492257E-19 | -3.750357E-25 |
| 9 | 0 | -3.091858E-03 | 1.377575E-04 | -3.460604E-06 | 1.078735E-08 | 2.519247E-18 | -3.747062E-25 |
| 10 | 0 | -2.744151E-04 | 4.956075E-06 | 2.092992E-06 | -1.435937E-08 | -1.526479E-18 | -3.750219E-25 |
| 11 | 0 | 1.358191E-03 | -4.592042E-06 | 2.970272E-06 | 1.702836E-07 | -2.749622E-17 | -3.750857E-25 |
| 12 | 0 | -1.825414E-04 | -1.266936E-04 | 5.146366E-06 | -6.207953E-08 | 2.52213E-17 | -3.74892E-25 |
| 13 | 0 | 1.516125E-03 | 4.207806E-06 | 8.095212E-08 | 7.793424E-08 | -2.851015E-17 | -3.754732E-25 |
| 14 | 0 | 1.502863E-03 | 4.91233E-05 | -5.968536E-07 | -1.085917E-08 | 1.080894E-17 | -3.730828E-25 |
| 15 | 0 | -1.617167E-04 | 1.812244E-06 | -6.870529E-08 | -8.048746E-09 | 8.534476E-18 | -3.792686E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6834 | mm | 0.00673 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.766 | mm | 0.0781 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.007 | mm | 0.232 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.643 | mm | 0.0611 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.468 | mm | 0.0597 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.831 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.667 | mm | 0.0693 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 6 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated 29.2576): patent's element focal lengths are at 555
  nm, the table index is at the d line (about 1% difference).
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
