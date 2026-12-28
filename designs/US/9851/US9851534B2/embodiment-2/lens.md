# Wide-angle lens, 5 elements, 1.933 mm, f/1.6

- lens: US9851534B2/embodiment-2
- source: US9851534B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.933
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.933 mm at
f/1.6, with a half field of 50 degrees.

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
- Half field: 50.0016 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.017633 | air | stop |
| 2 | 6.34633 | 0.624774 | 1.565 / 58 | element 1, asphere |
| 3 | -1.336 | 0.360605 | air | asphere |
| 4 | -0.52157 | 0.302683 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.74004 | 0.05 | air | asphere |
| 6 | 2.07971 | 0.6 | 1.565 / 58 | element 3, asphere |
| 7 | -5.87484 | 0.082571 | air | asphere |
| 8 | -1.96145 | 0.300517 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.27516 | 0.281239 | air | asphere |
| 10 | -1.23794 | 0.208473 | 1.65 / 21.4 | element 5, asphere |
| 11 | -4.09489 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.399999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 45.031907 | -2.52361E-01 | -2.84452E-03 | -8.54592E-01 | -6.92339E-01 | 5.73209E+00 | -1.20415E+01 |
| 3 | 0.356363 | -1.33782E-01 | -2.50516E-01 | 6.3819E-01 | -6.62762E-01 | -3.84009E-01 | 1.02173E-01 |
| 4 | -1.43439 | 3.01814E-02 | 5.25E-02 | 9.20756E-01 | -1.0212E+00 | -2.55516E+00 | 2.81468E+00 |
| 5 | -0.58633 | 1.35453E-01 | 5.03572E-01 | -9.15919E-02 | -3.94943E-01 | -3.07033E-03 | 1.74595E-01 |
| 6 | -49.844293 | -8.9473E-02 | -7.71751E-02 | 2.0534E-02 | 2.17466E-02 | 2.50633E-02 | -1.30316E-02 |
| 7 | 20.2538 | -1.51946E-01 | 1.33241E-02 | 1.40042E-02 | -1.95596E-02 | 8.57798E-03 | 6.3022E-03 |
| 8 | 0.954593 | 1.11864E-01 | -5.4367E-02 | 3.51006E-02 | 8.13004E-03 | -8.69568E-03 | -2.59224E-03 |
| 9 | -0.707723 | 8.78621E-03 | 3.15861E-02 | 6.13972E-03 | 3.02339E-03 | 2.15703E-03 | -1.06288E-03 |
| 10 | -0.370411 | 1.04771E-03 | 3.61403E-02 | 2.06494E-02 | 2.03916E-03 | -1.15268E-03 | -6.38058E-04 |
| 11 | -50 | 5.69996E-03 | 1.14704E-02 | -6.39985E-03 | 8.52755E-04 | 1.74399E-04 | -6.57554E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.93325 | mm | 0.00773 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.00628 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.97113 | mm | 0.0478 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78602 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.73869 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.78765 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element4` (calculated 4.78198), `f_element5` (calculated -2.81056): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
