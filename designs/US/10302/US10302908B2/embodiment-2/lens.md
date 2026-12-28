# Wide-angle lens, 6 elements, 3.101 mm, f/1.4

- lens: US10302908B2/embodiment-2
- source: US10302908B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.101
- f_number: 1.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 10 aspheric surfaces. The focal length is 3.101 mm at
f/1.4, with a half field of 100 degrees.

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
| 1 | 62.80286 | 1.988679 | 1.8045 / 39.63 | element 1 |
| 2 | 11.43829 | 6.048527 | air |  |
| 3 | 76.0043 | 1.9286 | 1.565 / 58 | element 2, asphere |
| 4 | 8.46455 | 5.319763 | air | asphere |
| 5 | 86.57026 | 3.646821 | 1.65 / 21.4 | element 3, asphere |
| 6 | -17.262 | 11.75559 | air | asphere |
| 7 | infinity | 0.694658 | air | stop |
| 8 | 127.5429 | 0.788509 | 1.565 / 58 | element 4, asphere |
| 9 | -16.3582 | 0.173697 | air | asphere |
| 10 | 7.06044 | 5.972578 | 1.565 / 58 | element 5, asphere |
| 11 | -6.70081 | 1.029757 | air | asphere |
| 12 | -6.9874 | 4.302377 | 1.65 / 21.4 | element 6, asphere |
| 13 | 28.62932 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.000456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 16.916884 | 1.18668E-05 | -1.66324E-07 | -1.53973E-09 | 1.46657E-12 |
| 4 | -0.157674 | -7.7719E-05 | -8.73694E-07 | 1.62204E-10 | 9.56416E-11 |
| 5 | 50 | 6.05646E-05 | 4.82786E-07 | 6.20898E-10 | 2.05212E-11 |
| 6 | -5.352492 | 2.8367E-05 | 1.44941E-07 | 6.33469E-10 | -7.56361E-11 |
| 8 | 50 | 1.4891E-04 | -2.21294E-05 | -2.1556E-06 | -1.54881E-07 |
| 9 | -2.756971 | -2.98142E-05 | -2.03518E-05 | -1.84963E-06 | -8.61308E-08 |
| 10 | -0.668221 | -2.79338E-04 | -5.19148E-06 | -1.00706E-07 | -9.38025E-09 |
| 11 | 0.194461 | 1.47568E-04 | 1.09271E-05 | -2.01085E-07 | 1.07574E-08 |
| 12 | 1.006557 | -1.2989E-03 | 9.91485E-05 | -1.93065E-06 | 1.39809E-07 |
| 13 | 44.17376 | 1.5333E-04 | -8.09421E-05 | -3.91415E-06 | 1.27261E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.101 | mm | 0.0124 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.6094 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.9816 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.2676 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 25.6315 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.1955 | mm | 0.0576 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.17801 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 22.4525), `f_element6` (calculated -8.2484): patent
  computes focal lengths at its 555 nm reference wavelength; the table's indices are d-line (about
  1% for high-dispersion elements).
