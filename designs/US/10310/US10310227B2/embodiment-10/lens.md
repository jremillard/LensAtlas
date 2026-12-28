# Miniature camera lens, 7 elements, 4.15 mm, f/1.49

- lens: US10310227B2/embodiment-10
- source: US10310227B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 1.49
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.15 mm at f/1.49, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.572 | air | stop |
| 2 | 1.872 | 0.618 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.434 | 0.03 | air | asphere |
| 4 | 2.145 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.398 | 0.177 | air | asphere |
| 6 | 2.898 | 0.617 | 1.544 / 56 | element 3, asphere |
| 7 | -33.635 | 0.027 | air | asphere |
| 8 | infinity | 0.345 | air |  |
| 9 | -149.822 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | 88.767 | 0.184 | air | asphere |
| 11 | -2.416 | 0.35 | 1.639 / 23.5 | element 5, asphere |
| 12 | -3.223 | 0.046 | air | asphere |
| 13 | 1.775 | 0.32 | 1.544 / 56 | element 6, asphere |
| 14 | 2.59 | 0.46 | air | asphere |
| 15 | 2.809 | 0.32 | 1.544 / 56 | element 7, asphere |
| 16 | 1.408 | 0.3 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.000000000000000039699 | 3.2023E-03 | -5.8603E-03 | 9.9123E-03 | -1.4182E-02 | 8.7406E-03 | -2.1594E-03 | 0 |
| 3 | -1 | 1.087E-02 | 1.3768E-02 | -3.8938E-02 | 4.6011E-02 | -2.1121E-02 | 3.0071E-03 | 0 |
| 4 | -1.1221 | -9.6081E-02 | 2.9833E-02 | -2.6583E-03 | 1.4324E-02 | -1.2738E-02 | 2.8778E-03 | 0 |
| 5 | -0.79815 | -1.0433E-01 | 2.7343E-02 | 3.556E-02 | -3.2237E-02 | 7.2837E-03 | -3.7778E-04 | 0 |
| 6 | -32.291 | 1.6101E-01 | -1.8095E-01 | 1.901E-01 | -1.2024E-01 | 4.186E-02 | -5.7201E-03 | 0 |
| 7 | -1 | -3.3463E-02 | -7.0869E-03 | 1.34E-02 | -1.1376E-02 | 5.3028E-03 | -2.4906E-04 | 0 |
| 9 | -1 | -1.3684E-01 | -1.9627E-02 | -5.0533E-02 | 1.2639E-01 | -8.4128E-02 | 1.6556E-02 | 0 |
| 10 | 0.00000000033068 | -6.601E-02 | -6.5929E-02 | 3.8348E-03 | 2.3859E-02 | -1.4997E-02 | 2.7126E-03 | 0 |
| 11 | -10.342 | 1.3547E-01 | -3.2418E-01 | 6.8507E-01 | -1.1145E+00 | 1.1103E+00 | -6.8393E-01 | 2.4355E-01 |
| 12 | -63.993 | -2.2973E-01 | 3.7105E-01 | -3.8078E-01 | 3.2452E-01 | -2.236E-01 | 1.0184E-01 | -2.6846E-02 |
| 13 | -3.8685 | -1.2403E-01 | 5.935E-02 | -8.2861E-02 | 6.0664E-02 | -2.361E-02 | 4.2513E-03 | -1.6125E-04 |
| 14 | -3.1193 | 3.0041E-02 | -1.2412E-01 | 9.0547E-02 | -3.9182E-02 | 1.1073E-02 | -2.0419E-03 | 2.3056E-04 |
| 15 | -22.279 | -3.1421E-01 | 2.4494E-01 | -1.3944E-01 | 5.9963E-02 | -1.7983E-02 | 3.4995E-03 | -4.1314E-04 |
| 16 | -7.6328 | -1.9036E-01 | 1.3186E-01 | -7.0957E-02 | 2.6103E-02 | -6.4425E-03 | 1.0284E-03 | -1.0085E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -4.4862E-02 | 3.2762E-03 |
| 12 | 3.6486E-03 | -1.9625E-04 |
| 13 | -3.998E-05 | 3.4595E-06 |
| 14 | -1.4166E-05 | 3.5695E-07 |
| 15 | 2.6617E-05 | -7.1395E-07 |
| 16 | 5.5541E-06 | -1.3328E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -84.42 | mm | 0.675 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.18 | mm | 0.145 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00036 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.64 | mm | 0.0451 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
