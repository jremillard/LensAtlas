# Miniature camera lens, 4 elements, 1.278 mm, f/2

- lens: US9817211B2/embodiment-5
- source: US9817211B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.278
- f_number: 2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 4 elements and 8 aspheric surfaces. The focal length is 1.278 mm at f/2,
with a half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.028 | air |  |
| 2 | infinity | -0.028 | air | stop |
| 3 | 0.946 | 0.3 | 1.544 / 56 | element 1, asphere |
| 4 | -1.658 | 0.046 | air | asphere |
| 5 | -4.611 | 0.17 | 1.634 / 23.9 | element 2, asphere |
| 6 | 1.883 | 0.105 | air | asphere |
| 7 | -0.937 | 0.292 | 1.544 / 56 | element 3, asphere |
| 8 | -0.339 | 0.02 | air | asphere |
| 9 | 0.809 | 0.17 | 1.544 / 56 | element 4, asphere |
| 10 | 0.307 | 0.46 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.167 |  |
| 12 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.1006 | -3.3639E-01 | 1.2822E+01 | -5.0103E+02 | 7.574E+03 | -5.8637E+04 | 1.7412E+05 | 0 |
| 4 | -5.0371 | -1.6243E+00 | -7.1668E+00 | 8.0763E+01 | 2.3102E+01 | -6.2883E+03 | 3.1344E+04 | 0 |
| 5 | -648.59 | -2.1517E+00 | -2.5841E+00 | 1.3858E+02 | -1.2824E+03 | 6.3984E+03 | -8.1839E+03 | 0 |
| 6 | 15.981 | 2.0951E-01 | -1.9888E+01 | 2.7874E+02 | -2.5059E+03 | 1.1804E+04 | -2.2E+04 | 0 |
| 7 | 0.1267 | 3.1277E+00 | -4.2017E+01 | 4.7364E+02 | -2.8125E+03 | 1.0734E+04 | -2.065E+04 | 7.0938E+03 |
| 8 | -5.0748 | -4.4952E+00 | 5.1336E+01 | -6.2107E+02 | 5.713E+03 | -3.1403E+04 | 9.9514E+04 | -1.3477E+05 |
| 9 | -4.4007 | -2.8762E+00 | -2.1357E+00 | 9.7491E+01 | -5.4995E+02 | 1.4798E+03 | -1.9389E+03 | 9.9149E+02 |
| 10 | -4.7054 | -1.9584E+00 | 5.8741E+00 | -1.1064E+01 | 3.5912E+00 | 2.4618E+01 | -4.5361E+01 | 2.5929E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.278 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.149 | mm | 0.00919 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.047 | mm | 0.0164 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.829 | mm | 0.00663 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.029 | mm | 0.00823 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -2.08764): printed -2.047, the table gives -2.088
  (2%), more than the d-line/green-wavelength shift that explains the other embodiments.
