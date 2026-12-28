# Miniature camera lens, 5 elements, 1.29 mm, f/1.97

- lens: US9335514B2/embodiment-2
- source: US9335514B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 1.97
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.29 mm at f/1.97, with a half field of 42.1 degrees.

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
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.909 | 0.377 | 1.544 / 55.9 | element 1, asphere |
| 2 | 46.419 | 0.338 | air | asphere |
| 3 | infinity | 0.008 | air | stop |
| 4 | 12.561 | 0.378 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.065 | 0.066 | air | asphere |
| 6 | -3.955 | 0.15 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.557 | 0.047 | air | asphere |
| 8 | -4.29 | 0.575 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.425 | 0.03 | air | asphere |
| 10 | 0.877 | 0.28 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.357 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 61.554 | 3.3339E-01 | -1.0947E-01 | -9.1547E-02 | 6.6984E-01 | -7.1071E-01 | 3.8784E-01 | -4.0866E-02 |
| 2 | 90 | 7.2362E-01 | 1.0321E-02 | -8.3536E+00 | 5.5731E+01 | -1.5856E+02 | 2.2502E+02 | -1.3609E+02 |
| 4 | 7.7712 | -6.5889E-01 | 2.0026E+01 | -5.9105E+02 | 7.9877E+03 | -5.5871E+04 | 1.6602E+05 | -1.0036E+05 |
| 5 | -2.732 | -2.9914E+00 | 2.8465E+01 | -4.3556E+02 | 4.484E+03 | -2.7864E+04 | 9.3271E+04 | -1.2947E+05 |
| 6 | 45.014 | -5.8772E+00 | 4.4935E+01 | -4.7183E+02 | 3.8366E+03 | -1.8843E+04 | 5.1491E+04 | -5.9571E+04 |
| 7 | -74.563 | -4.6319E-01 | -2.2086E+00 | 5.1258E+00 | -2.4781E+00 | 1.0313E-01 | 8.7363E-02 | -2.0845E+00 |
| 8 | 13.947 | 1.7464E+00 | -8.5015E+00 | 9.6284E+00 | 4.9798E+01 | -1.8619E+02 | 2.4901E+02 | -1.2798E+02 |
| 9 | -4.0076 | -2.3657E+00 | 1.1635E+01 | -4.2412E+01 | 9.54E+01 | -9.7813E+01 | 3.5946E+01 | -2.1978E+00 |
| 10 | -7.7352 | -5.9616E-01 | 6.8964E-01 | -2.318E+00 | 6.3188E+00 | -9.072E+00 | 6.7183E+00 | -1.999E+00 |
| 11 | -3.7238 | -6.4353E-01 | 1.1964E+00 | -2.3234E+00 | 3.2857E+00 | -2.8982E+00 | 1.3816E+00 | -2.6867E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.19 | mm | 0.162 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.82 | mm | 0.00656 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
