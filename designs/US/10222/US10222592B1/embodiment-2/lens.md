# Miniature camera lens, 6 elements, 3.801 mm, f/2.1

- lens: US10222592B1/embodiment-2
- source: US10222592B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.1
- half_field_deg: 38.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.1, with a half field of
38.23 degrees.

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
- Half field: 38.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.479 | 0.24 | 1.6397 / 23.53 | 1 in the patent, element 1, asphere |
| 3 | 1.443 | 0.047 | air | 2 in the patent, asphere |
| 4 | 1.426 | 0.596 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -12.909 | 0.554 | air | 4 in the patent, asphere |
| 6 | 8.993 | 0.241 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 4.473 | 0.388 | air | 6 in the patent, asphere |
| 8 | -2.229 | 0.725 | 1.5445 / 55.99 | 7 in the patent, element 4, asphere |
| 9 | -1.386 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.098 | 0.33 | 1.8014 / 45.45 | 9 in the patent, element 5, asphere |
| 11 | 5.031 | 0.832 | air | 10 in the patent, asphere |
| 12 | -3.191 | 0.25 | 1.8208 / 42.71 | 11 in the patent, element 6, asphere |
| 13 | 6.203 | 0.143 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.033 | -5.508E-03 | -4.3422E-02 | -4.4228E-02 | 6.7714E-02 | 3.403E-02 | -1.1575E-01 | 5.9676E-02 |
| 3 | -9.2042 | -2.507E-02 | -2.2661E-02 | -5.9937E-02 | 9.6088E-02 | -4.5432E-02 | -1.8265E-02 | 2.0068E-02 |
| 4 | -7.2542 | 6.7222E-02 | 2.2099E-02 | -4.0789E-02 | 3.4745E-02 | -3.6543E-03 | -6.9311E-03 | 1.8832E-03 |
| 5 | 0 | -3.157E-02 | 1.9539E-02 | 3.0469E-02 | -4.147E-02 | 2.7439E-02 | -1.6183E-02 | 3.5895E-03 |
| 6 | 0 | -2.4695E-01 | -9.344E-04 | 4.6269E-02 | -7.9152E-02 | 9.8709E-03 | 7.2411E-02 | -3.7906E-02 |
| 7 | 0 | -1.9955E-01 | 4.2799E-02 | -1.3556E-02 | 2.2263E-03 | 4.526E-03 | 1.9628E-04 | 6.4311E-04 |
| 8 | 1.6798 | 5.2478E-02 | -3.9907E-02 | 9.9335E-03 | -5.1021E-04 | -1.5248E-03 | 2.7544E-04 | 1.1431E-03 |
| 9 | -1.9587 | -6.2571E-02 | 2.043E-03 | 2.6039E-03 | -1.5609E-03 | -1.9264E-04 | 3.9203E-04 | -4.1078E-05 |
| 10 | 0 | -3.8429E-02 | 3.2341E-03 | 4.8274E-05 | -3.1667E-04 | -1.5319E-05 | 2.3464E-05 | -4.5332E-06 |
| 11 | 0 | -1.3214E-02 | -4.0963E-04 | 4.312E-04 | -2.19E-05 | -2.5053E-05 | -1.1314E-06 | 7.5452E-07 |
| 12 | -9.1592 | -3.004E-02 | 5.1741E-03 | 5.5572E-04 | -9.1612E-05 | -1.3363E-05 | -1.0637E-06 | 5.2396E-07 |
| 13 | 3.3201 | -3.87E-02 | 3.9688E-03 | -6.473E-07 | -3.2073E-05 | -5.8621E-06 | 1.3244E-08 | 9.7115E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.23 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
