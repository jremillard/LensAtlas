# Miniature camera lens, 6 elements, 5.47 mm, f/2.4

- lens: US9170400B2/embodiment-5
- source: US9170400B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.47
- f_number: 2.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.47 mm at f/2.4, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.577 | 0.662 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.277 | 0.115 | air | asphere |
| 3 | infinity | 0.429 | air | stop |
| 4 | 5.533 | 0.3 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.011 | 0.42 | air | asphere |
| 6 | -32.051 | 1.023 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.133 | 0.442 | air | asphere |
| 8 | -5.116 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | -5.692 | 0.053 | air | asphere |
| 10 | 11.928 | 1.285 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.784 | 0.416 | air | asphere |
| 12 | -11.431 | 0.45 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.485 | 0.7 | air | asphere |
| 14 | infinity | 0.37 | 1.517 / 64.2 |  |
| 15 | infinity | 0.543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.4135 | -9.694E-04 | 5.3512E-04 | 4.0954E-04 | -2.8029E-04 | 8.5124E-05 | 4.8763E-05 |
| 2 | -1 | 8.4522E-03 | 1.5008E-03 | 1.9909E-03 | -6.7625E-04 | -5.6166E-04 | 4.6338E-04 |
| 4 | -2.2991 | -4.8792E-02 | -1.9238E-03 | -4.2968E-03 | 8.2036E-04 | 6.2275E-05 | -6.4731E-04 |
| 5 | -4.9808 | -1.8128E-02 | -2.3896E-03 | 9.6417E-04 | -6.6859E-04 | -8.1471E-05 | 4.8787E-05 |
| 6 | 3 | -1.3105E-02 | -5.3979E-04 | -1.7333E-04 | -6.2323E-04 | 4.0376E-05 | 3.2766E-06 |
| 7 | 2.9751 | -2.4973E-02 | -4.4316E-03 | -6.7514E-05 | -4.6883E-05 | -7.5032E-06 | 0 |
| 8 | 4.5611 | 9.7054E-03 | 5.4908E-04 | -8.696E-04 | 4.6688E-04 | -5.9519E-05 | 2.3709E-06 |
| 9 | 2.1663 | 2.3573E-03 | 2.7852E-03 | 2.5116E-04 | -2.1363E-06 | -8.0634E-06 | 0 |
| 10 | -20 | -5.9323E-03 | 3.9806E-04 | -4.9017E-04 | 6.4372E-05 | 9.3697E-06 | -1.5531E-06 |
| 11 | -6.1133 | -2.8753E-03 | 1.5337E-03 | -1.0319E-03 | 1.815E-04 | -2.6402E-06 | -9.4239E-07 |
| 12 | -1 | -2.9779E-02 | 5.4311E-04 | 6.5969E-04 | -3.5757E-05 | -3.563E-06 | 2.4855E-07 |
| 13 | -5.9948 | -2.3111E-02 | 3.2477E-03 | -3.1469E-04 | 1.4292E-05 | -1.2185E-07 | -8.0503E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.47 | mm | 0.0219 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.14 | mm | 0.0491 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.67 | mm | 0.0854 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.62 | mm | 0.133 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -113.93 | mm | 0.911 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
