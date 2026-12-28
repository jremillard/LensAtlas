# Wide-angle lens, 6 elements, 2.808 mm, f/1.6

- lens: US10558015B2/embodiment-3
- source: US10558015B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.808
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 8 aspheric surfaces. The focal length is 2.808 mm at f/1.6,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.398124 | 7.214 | 1.702 / 41.15 | element 1 |
| 2 | 7.117272355 | 5.788 | air |  |
| 3 | -13.29213699 | 10 | 2.003 / 19.32 | element 2 |
| 4 | -18.37509887 | 7.005 | air |  |
| 5 | 5.039114804 | 1.398 | 1.514 / 56.8 | element 3, asphere |
| 6 | -15.53136631 | -0.14 | air | asphere |
| 7 | infinity | 2.378 | air | stop in the patent, stop |
| 8 | -18.68613609 | 0.577 | 1.661 / 20.4 | element 4, asphere |
| 9 | 4.086545927 | 0.141 | air | asphere |
| 10 | 4.927609282 | 2.974 | 1.565 / 58 | element 5, asphere |
| 11 | -4.551946605 | 1.389 | air | asphere |
| 12 | 9.184876531 | 1.916 | 1.514 / 56.8 | element 6, asphere |
| 13 | 4.845500046 | 0.8 | air | asphere |
| 14 | infinity | 0.5 | 1.517 / 64.13 |  |
| 15 | infinity | 0.371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0.1318519 | 6.405246E-05 | 2.278341E-05 | -3.672908E-06 | 3.748457E-07 |
| 6 | 3.120384 | 2.103942E-03 | -1.050629E-04 | 6.168906E-06 | -1.224682E-07 |
| 8 | -14.94442 | -1.598286E-03 | -9.177115E-04 | 1.011405E-04 | -4.919835E-06 |
| 9 | 0.02744228 | -7.291825E-03 | 9.730714E-05 | 1.101816E-06 | -6.849076E-07 |
| 10 | -7.864013 | 1.405243E-04 | 1.837602E-04 | -2.173368E-05 | 7.328496E-07 |
| 11 | -2.263702 | -3.919567E-03 | 2.683449E-04 | -1.229452E-05 | 4.222621E-07 |
| 12 | -42.06923 | -1.679499E-03 | -3.51852E-04 | 5.047353E-05 | -3.851055E-06 |
| 13 | -7.030803 | -2.640099E-03 | -4.507651E-05 | -2.600391E-05 | 1.161811E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.808 | mm | 0.0112 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.765 | mm | 0.0941 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4537.46 | mm | 36.3 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.553 | mm | 0.0604 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.978 | mm | 0.0398 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.709 | mm | 0.0377 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.405 | mm | 0.187 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -3226.5): nearly afocal thick element (f2 = -4537),
  very sensitive to index and rounding.
- **Doubtful value** `f_element4` (calculated -5.02231): printed element focal length differs about
  1% from the listed index (high-dispersion material), apparently another wavelength.
