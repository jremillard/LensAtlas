# Wide-angle lens, 6 elements, 1.836 mm, f/1.6

- lens: US10302908B2/embodiment-3
- source: US10302908B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.836
- f_number: 1.6
- half_field_deg: 89.96
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 10 aspheric surfaces. The focal length is 1.836 mm at
f/1.6, with a half field of 89.96 degrees.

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
- Half field: 89.9632 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.674 | 2.215624 | 1.59349 / 67 | element 1 |
| 2 | 11.90514 | 2.286934 | air |  |
| 3 | 26.79915 | 2.056548 | 1.565 / 58 | element 2, asphere |
| 4 | 4.45011 | 7.435645 | air | asphere |
| 5 | 6.92547 | 6.507416 | 1.65 / 21.4 | element 3, asphere |
| 6 | 5.51296 | 0.590407 | air | asphere |
| 7 | infinity | 0.439578 | air | stop |
| 8 | -14.7382 | 1.186221 | 1.565 / 58 | element 4, asphere |
| 9 | -3.47435 | 0.550702 | air | asphere |
| 10 | 8.40411 | 2.900086 | 1.565 / 58 | element 5, asphere |
| 11 | -3.14015 | 1.770831 | air | asphere |
| 12 | -2.59697 | 0.691679 | 1.65 / 21.4 | element 6, asphere |
| 13 | -3.83947 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.018333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.207821 | 3.81617E-04 | -1.37985E-06 | -1.60846E-08 | 7.46842E-11 |
| 4 | -0.659944 | -5.14797E-04 | 2.77561E-05 | -3.10192E-07 | -6.42161E-09 |
| 5 | -7.079241 | 2.79872E-03 | -4.96109E-05 | 1.71448E-06 | 2.98519E-09 |
| 6 | -5.593145 | 1.79754E-02 | 4.99762E-03 | -2.26081E-03 | 9.34684E-04 |
| 8 | -11.775969 | -3.48587E-03 | -1.33176E-03 | 8.57209E-04 | -2.57339E-04 |
| 9 | 1.641574 | 1.85449E-03 | -3.61185E-04 | 1.08129E-04 | -1.4603E-05 |
| 10 | 1.094279 | 1.18729E-03 | -4.18982E-05 | 6.44869E-06 | -2.29714E-07 |
| 11 | -2.137734 | 7.03991E-04 | 5.37508E-05 | 9.62408E-06 | 3.40943E-07 |
| 12 | -0.55851 | 2.28505E-04 | 2.19497E-04 | 1.9247E-05 | 9.49907E-07 |
| 13 | -2.139927 | 4.58047E-04 | -4.31906E-05 | 1.28326E-06 | 7.72286E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83598 | mm | 0.00734 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.6321 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.73916 | mm | 0.0779 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 50.0437 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.72642 | mm | 0.0618 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.43648 | mm | 0.0355 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.705 | mm | 0.126 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 51.0316): patent computes focal lengths at its 555 nm
  reference wavelength; the table's indices are d-line (about 1% for high-dispersion elements).
