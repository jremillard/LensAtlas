# Wide-angle lens, 6 elements, 1.25 mm, f/1.69

- lens: US10509202B2/embodiment-5
- source: US10509202B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: 1.69
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.25 mm at f/1.69, with a half field of 62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.437 | 0.858 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.657 | 0.247 | air | asphere |
| 3 | 1.338 | 0.719 | 1.511 / 56.8 | element 2, asphere |
| 4 | 0.747 | 1.885 | air | asphere |
| 5 | -37.192 | 0.662 | 1.66 / 20.4 | element 3, asphere |
| 6 | -4.654 | 0.822 | air | asphere |
| 7 | -3.132 | 1.418 | 1.544 / 56 | element 4, asphere |
| 8 | -2.202 | 0.991 | air | asphere |
| 9 | infinity | 0.04 | air | stop |
| 10 | 4.234 | 0.716 | 1.544 / 56 | element 5, asphere |
| 11 | -4.132 | 1.038 | air | asphere |
| 12 | 6.549 | 1.164 | 1.614 / 26 | element 6, asphere |
| 13 | -2.847 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.7021 | 9.3345E-03 | -1.1834E-03 | 5.1163E-05 | -7.1524E-07 | 0 | 0 |
| 2 | -0.55225 | 3.4379E-03 | -3.2881E-03 | 4.8069E-04 | -2.0053E-05 | 0 | 0 |
| 3 | -2.4199 | 7.0338E-02 | -3.6609E-02 | 7.5107E-03 | -7.6067E-04 | 3.6789E-05 | -6.7499E-07 |
| 4 | -1.1885 | 3.3369E-02 | 1.9735E-02 | -2.9345E-02 | 9.9926E-03 | -1.4447E-03 | 7.6806E-05 |
| 5 | -90 | 1.3169E-02 | 2.855E-02 | -1.8106E-02 | 5.4357E-03 | -8.1746E-04 | 4.6647E-05 |
| 6 | -7.5672 | 3.1957E-02 | 9.3252E-03 | -1.3476E-02 | 6.352E-03 | -1.3513E-03 | 1.0382E-04 |
| 7 | -0.15111 | 7.324E-03 | -2.0946E-02 | 1.6614E-02 | -6.3853E-03 | 1.2461E-03 | -9.4404E-05 |
| 8 | -2.5662 | -5.4404E-03 | -5.2091E-03 | 1.1525E-02 | -8.3912E-03 | 2.8242E-03 | -3.3939E-04 |
| 10 | 3.5865 | 2.3752E-02 | -4.6959E-04 | -2.6291E-04 | 9.6415E-03 | -1.673E-03 | 0 |
| 11 | -10.041 | -4.8428E-03 | 9.3178E-03 | 4.4593E-03 | 3.1751E-03 | -2.8262E-03 | 0 |
| 12 | 10.088 | 6.0622E-02 | -1.8706E-01 | 1.8586E-01 | -1.0876E-01 | 3.6303E-02 | -5.9797E-03 |
| 13 | -0.5935 | 4.7408E-01 | -4.9905E-01 | 2.6524E-01 | -7.8227E-02 | 1.1578E-02 | -6.7468E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.56 | mm | 0.0925 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8 | mm | 0.064 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.87 | mm | 0.071 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
