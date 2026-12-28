# Miniature camera lens, 6 elements, 7.5 mm, f/2.27

- lens: US10466444B2/embodiment-6
- source: US10466444B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 2.27
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.5 mm at f/2.27, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.809 | air | stop |
| 2 | 2.086 | 0.837 | 1.545 / 56.1 | element 1, asphere |
| 3 | 10.431 | 0.04 | air | asphere |
| 4 | 4.771 | 0.22 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.372 | 0.49 | air | asphere |
| 6 | infinity | -0.46 | air |  |
| 7 | 2.331 | 0.632 | 1.544 / 56 | element 3, asphere |
| 8 | 5.269 | 1.142 | air | asphere |
| 9 | 40.883 | 0.235 | 1.566 / 37.4 | element 4, asphere |
| 10 | 2.444 | 0.366 | air | asphere |
| 11 | infinity | 1.136 | air |  |
| 12 | -4.787 | 0.611 | 1.669 / 19.5 | element 5, asphere |
| 13 | -2.458 | 0.066 | air | asphere |
| 14 | -1.928 | 0.25 | 1.544 / 56 | element 6, asphere |
| 15 | -3.68 | 0.3 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.23308 | -3.9067E-03 | 2.5914E-03 | -2.1298E-03 | 1.4052E-04 | 3.0102E-04 | -1.1334E-04 | 0 |
| 3 | 16.059 | 7.6803E-02 | -3.7445E-02 | -2.2869E-02 | 3.7612E-02 | -1.61E-02 | 2.2996E-03 | 0 |
| 4 | -98.925 | 1.4844E-01 | -1.5126E-01 | 5.8588E-02 | 6.2538E-03 | -9.6311E-03 | 1.7432E-03 | 0 |
| 5 | -24.814 | 1.8844E-01 | -8.0331E-02 | -1.3096E-01 | 1.8577E-01 | -8.4679E-02 | 1.3368E-02 | 0 |
| 7 | -12.821 | 1.0616E-01 | 1.261E-01 | -3.4932E-01 | 3.1873E-01 | -1.3031E-01 | 1.9906E-02 | 0 |
| 8 | 3.8538 | -3.9212E-02 | 3.8032E-02 | -5.4617E-02 | 4.2517E-02 | -1.8562E-02 | 3.249E-03 | 0 |
| 9 | 37.293 | -2.9931E-01 | 2.0859E-01 | -2.4859E-01 | 3.9958E-01 | -4.6142E-01 | 2.8403E-01 | -6.8897E-02 |
| 10 | -10.061 | -1.3797E-01 | 1.6541E-01 | -5.64E-02 | 2.3208E-02 | -1.3325E-02 | 7.7415E-03 | 9.1147E-04 |
| 12 | 4.2771 | -1.871E-02 | 2.1137E-02 | -1.1629E-01 | 1.7306E-01 | -1.2696E-01 | 4.3907E-02 | -5.6115E-03 |
| 13 | -0.12761 | -6.1984E-02 | 4.1996E-02 | -2.4981E-02 | 1.7077E-02 | -1.111E-02 | 3.2479E-03 | -2.8914E-04 |
| 14 | -7.7797 | -2.4084E-01 | 3.4993E-01 | -2.8396E-01 | 1.3587E-01 | -3.7238E-02 | 5.4744E-03 | -3.3744E-04 |
| 15 | -5.1371 | -9.5946E-02 | 2.0356E-01 | -2.0411E-01 | 1.0905E-01 | -3.2742E-02 | 5.2303E-03 | -3.4437E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.32 | mm | 0.0586 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.83 | mm | 0.0546 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
