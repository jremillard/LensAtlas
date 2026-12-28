# Wide-angle lens, 5 elements, 2.024 mm, f/1.8

- lens: US9823444B2/embodiment-4
- source: US9823444B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.024
- f_number: 1.8
- half_field_deg: 69.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 6 aspheric surfaces. The focal length is 2.024 mm at f/1.8,
with a half field of 69.8 degrees.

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
- Half field: 69.7997 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.53627 | 5 | 1.593493 / 67.0018 | element 1 |
| 2 | 6.00969 | 6.424281 | air |  |
| 3 | 3.68809 | 0.4 | 1.565 / 58 | element 2, asphere |
| 4 | 1.71293 | 1.068001 | air | asphere |
| 5 | 3.5587 | 3.393058 | 1.80809 / 22.76 | element 3 |
| 6 | 3.81838 | 0.234098 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 16.57092 | 2.094562 | 1.565 / 58 | element 4, asphere |
| 9 | -2.13492 | 0.05 | air | asphere |
| 10 | 4.99277 | 1.435636 | 1.565 / 58 | element 5, asphere |
| 11 | 17.09941 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.4344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.186808 | 2.26479E-03 | -2.3915E-04 | -1.51535E-04 | 8.31548E-06 | -4.1694E-18 | -2.04711E-20 |
| 4 | -0.463621 | 8.00299E-03 | -1.04528E-03 | 1.85404E-04 | -1.57869E-04 | -4.18204E-18 | -2.04704E-20 |
| 8 | -50 | -2.39805E-02 | 3.00408E-04 | -7.546E-03 | 4.58449E-04 | -4.18214E-18 | -2.04703E-20 |
| 9 | 0.225852 | 3.64499E-03 | -4.61449E-04 | 3.43762E-04 | -2.08891E-05 | -4.18541E-18 | -2.04707E-20 |
| 10 | -0.606927 | -8.15824E-04 | -1.10551E-04 | 4.00244E-05 | 5.99226E-06 | -4.1952E-18 | -2.05762E-20 |
| 11 | 45.188404 | -1.34149E-03 | -8.20069E-04 | 1.17441E-05 | 1.38639E-05 | -3.99641E-18 | -2.03328E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02426 | mm | 0.0081 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.4609 | mm | 0.0997 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.08928 | mm | 0.0487 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.35869 | mm | 0.0749 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.47772 | mm | 0.0278 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.9301 | mm | 0.0954 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 9.46746): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
