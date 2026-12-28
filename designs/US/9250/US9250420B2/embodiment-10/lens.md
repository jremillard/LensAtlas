# Miniature camera lens, 5 elements, 2.99 mm, f/2.23

- lens: US9250420B2/embodiment-10
- source: US9250420B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.23
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.99 mm at f/2.23, with a half field of 43.2 degrees.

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
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 1.9 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.58 | 0.202 | air | asphere |
| 4 | 14.629 | 0.376 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.71 | 0.03 | air | asphere |
| 6 | 3.763 | 0.233 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.654 | 0.573 | air | asphere |
| 8 | -1.203 | 0.646 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.845 | 0.034 | air | asphere |
| 10 | 1.465 | 0.512 | 1.64 / 23.3 | element 5, asphere |
| 11 | 0.847 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3307 | -4.7348E-02 | -5.5253E-02 | -2.3984E-01 | 1.6622E-01 | -2.215E-01 | 0 | 0 |
| 3 | -18.467 | -3.4546E-02 | -3.8829E-01 | 4.1972E-02 | -1.0375E+00 | 1.5861E+00 | 0 | 0 |
| 4 | -65.988 | -7.1647E-02 | -1.1107E+00 | 4.6883E+00 | -1.5502E+01 | 2.4047E+01 | -1.2644E+01 | 0 |
| 5 | -45.542 | -1.0372E+00 | 4.1528E+00 | -1.2231E+01 | 2.0247E+01 | -1.6477E+01 | 5.2008E+00 | 0 |
| 6 | -8.4284 | -3.9467E-01 | 1.2175E+00 | -3.0853E+00 | 4.5868E+00 | -3.3951E+00 | 8.7897E-01 | 0 |
| 7 | -1.0366 | -3.4675E-01 | 6.6259E-01 | -1.1371E+00 | 1.2324E+00 | -7.2194E-01 | 1.6638E-01 | 0 |
| 8 | -4.9143 | -8.677E-02 | -2.2387E-01 | 8.9307E-01 | -9.4054E-01 | 4.9727E-01 | -1.3803E-01 | 1.4812E-02 |
| 9 | -1.8044 | -3.9386E-03 | -1.5637E-01 | 2.0499E-01 | -9.0516E-02 | 5.8514E-02 | -3.2092E-02 | 5.8779E-03 |
| 10 | -2.6461 | -1.9562E-01 | 1.3303E-01 | -5.62E-02 | 1.4578E-02 | -2.2606E-03 | 1.9699E-04 | -7.9878E-06 |
| 11 | -4.3909 | -9.4624E-02 | 4.9582E-02 | -1.7076E-02 | 3.5924E-03 | -4.6871E-04 | 3.7015E-05 | -1.4741E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.34 | mm | 0.0907 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
