# Wide-angle lens, 7 elements, 3.454 mm, f/1.4

- lens: US9989739B2/table-24
- source: US9989739B2
- example: Table 24, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.454
- f_number: 1.4
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 6 aspheric surfaces. The focal length is 3.454 mm at f/1.4,
with a half field of 90 degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.67274538 | 2.461 | 1.801 / 34.97 | element 1 |
| 2 | 9.699015657 | 6.857 | air |  |
| 3 | -24.7692235 | 2.237 | 1.565 / 58 | element 2, asphere |
| 4 | 6.483797176 | 2.446 | air | asphere |
| 5 | 20.48291569 | 15.825 | 1.893 / 20.4 | element 3 |
| 6 | -38.91762965 | 1.169 | air |  |
| 7 | infinity | -0.854 | air | stop |
| 8 | 7.973023232 | 2.525 | 1.497 / 81.61 | element 4 |
| 9 | -19.23273402 | 2.342 | air |  |
| 10 | -11.26351416 | 0.491 | 2.003 / 19.32 | element 5 |
| 11 | 58.31178541 | 0.407 | air |  |
| 12 | 36.01747345 | 3.923 | 1.565 / 58 | element 6, asphere |
| 13 | -9.748388134 | 0.05 | air | asphere |
| 14 | 7.000754553 | 6.159 | 1.565 / 58 | element 7, asphere |
| 15 | 15.63425933 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.671 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.332773 | -1.349406E-06 | 4.098697E-07 | 3.9784E-09 | -4.187095E-11 |
| 4 | -1.861082 | 6.225339E-04 | -4.10962E-07 | 2.064657E-08 | 3.240164E-09 |
| 12 | -20.0329 | -1.286089E-04 | -5.566681E-05 | 1.427094E-06 | -5.258126E-08 |
| 13 | -7.423809 | -1.331489E-03 | 3.511665E-06 | 1.025195E-07 | -1.188508E-08 |
| 14 | -0.724061 | -3.598437E-04 | 2.172751E-06 | 1.033355E-07 | -9.549427E-10 |
| 15 | 2.965283 | 7.250703E-04 | -1.00539E-05 | -5.84064E-07 | 3.272168E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4541 | mm | 0.0138 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.493 | mm | 0.14 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.838 | mm | 0.0707 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.052 | mm | 0.136 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.676 | mm | 0.0934 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.295 | mm | 0.0744 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.969 | mm | 0.112 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 17.78 | mm | 0.142 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -9.37869): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
