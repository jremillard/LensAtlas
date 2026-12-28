# Wide-angle lens, 5 elements, 2.868 mm, f/2.4

- lens: US9835828B2/embodiment-6
- source: US9835828B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.868
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 2.868 mm at f/2.4,
with a half field of 70 degrees.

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
- Half field: 69.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.4659 | 8 | 1.617998 / 63.3959 | element 1 |
| 2 | 6.29582 | 10.61773 | air |  |
| 3 | -16.8718 | 3.690573 | 1.607 / 26.6 | element 2, asphere |
| 4 | 29.3861 | 0.088815 | air | asphere |
| 5 | infinity | 0.12187 | air | stop |
| 6 | 9.57049 | 2.045365 | 1.565 / 58 | element 3, asphere |
| 7 | -6.19802 | 0.058139 | air | asphere |
| 8 | 3.86559 | 2.902047 | 1.565 / 58 | element 4, asphere |
| 9 | -5.3534 | 0.130267 | air | asphere |
| 10 | -6.17983 | 0.480965 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.55617 | 0.7 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 2.450981 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 34.903102 | -1.92768E-03 | 1.06277E-05 | 5.66631E-05 | -8.68624E-06 | 7.43485E-07 | -5.21505E-12 |
| 4 | 50 | -8.60884E-04 | 1.47712E-04 | 1.92867E-04 | -2.21699E-05 | -6.32108E-08 | 1.64885E-08 |
| 6 | -19.218092 | 2.69932E-03 | -4.59967E-04 | 1.51443E-04 | -9.24736E-06 | 1.2499E-11 | -2.6671E-16 |
| 7 | -1.166364 | -1.91005E-03 | -4.59532E-05 | 5.91876E-10 | 2.21519E-06 | 2.86041E-07 | -4.12385E-08 |
| 8 | -0.418646 | -8.46687E-04 | 2.39114E-04 | 9.85747E-06 | 4.02814E-07 | 2.64171E-07 | 7.22658E-09 |
| 9 | -3.009454 | -2.34919E-03 | 1.69925E-03 | -1.38847E-04 | -5.5609E-05 | 1.30969E-05 | -5.48989E-07 |
| 10 | 3.790631 | 2.06907E-03 | 3.54119E-04 | -2.05407E-04 | 1.47078E-05 | -2.46793E-06 | 5.79422E-07 |
| 11 | 2.625393 | 6.52888E-03 | -1.86925E-03 | 9.27484E-05 | -2.92548E-05 | 6.02923E-06 | -1.11235E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86808 | mm | 0.0115 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.5428 | mm | 0.0843 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.0236 | mm | 0.136 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.96392 | mm | 0.0557 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.46944 | mm | 0.0358 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.93154 | mm | 0.0315 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -3.96481): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
