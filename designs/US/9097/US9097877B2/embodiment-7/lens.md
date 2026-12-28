# Wide-angle lens, 5 elements, 2.72 mm, f/2.45

- lens: US9097877B2/embodiment-7
- source: US9097877B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.45
- half_field_deg: 46.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.72 mm at
f/2.45, with a half field of 46.8 degrees.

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
- Half field: 46.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.188 | 0.383 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.632 | 0.027 | air | asphere |
| 3 | infinity | 0.296 | air | stop |
| 4 | 15.345 | 0.425 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.407 | 0.221 | air | asphere |
| 6 | -1.066 | 0.561 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.849 | 0.041 | air | asphere |
| 8 | 3.775 | 0.463 | 1.65 / 21.4 | element 4, asphere |
| 9 | 0.772 | 0.051 | air | asphere |
| 10 | 0.726 | 0.653 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.512 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.52772 | -3.4266E-02 | -1.1618E-01 | 1.3792E-01 | -1.7707E-01 | -4.4884E-01 | 6.8414E-01 | -3.3394E-01 |
| 2 | 1 | -8.0267E-02 | -1.862E-01 | 3.2938E-02 | 4.7509E-01 | -1.998E+00 | 1.3292E+00 | 3.4668E-02 |
| 4 | -49.959 | -1.5833E-01 | -2.5361E-01 | -2.0226E-01 | -4.3417E-01 | -3.2621E-01 | -2.0491E+00 | 2.0627E+00 |
| 5 | 17.98 | -1.0926E-01 | -9.5155E-02 | -9.4075E-02 | -1.6476E-02 | -1.76E-02 | -9.9373E-02 | 1.6115E-01 |
| 6 | -4.6788 | -2.131E-01 | -5.4449E-01 | 1.8894E+00 | -1.7996E+00 | 8.3118E-01 | -1.9132E-01 | 2.1871E-02 |
| 7 | -0.67303 | 1.3692E-02 | -6.8519E-01 | 3.1259E+00 | -6.8233E+00 | 8.4719E+00 | -5.4082E+00 | 1.3887E+00 |
| 8 | 5.7197 | -5.3893E-01 | 3.6319E-01 | 3.9164E-01 | -1.7118E+00 | 2.2887E+00 | -1.475E+00 | 3.6859E-01 |
| 9 | -23.876 | -2.7172E-01 | 2.0334E-01 | -2.689E-02 | -4.4315E-02 | 2.2495E-02 | -3.9733E-03 | 2.556E-04 |
| 10 | -24.751 | -2.1758E-01 | 2.8097E-01 | -1.6775E-01 | 5.4959E-02 | -1.0291E-02 | 1.0305E-03 | -4.2462E-05 |
| 11 | -11.264 | -6.4325E-03 | -2.5217E-02 | 2.0029E-02 | -7.4492E-03 | 1.5031E-03 | -1.5945E-04 | 6.898E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.4 | mm | 0.0592 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
