# Wide-angle lens, 7 elements, 3.671 mm, f/1.6

- lens: US10429617B2/embodiment-2
- source: US10429617B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.671
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.671 mm at
f/1.6, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.94537725 | 4 | 1.544 / 55.96 | element 1, asphere |
| 2 | 22.66583932 | 19.463 | air | asphere |
| 3 | 114.9776532 | 3.408 | 1.544 / 55.96 | element 2, asphere |
| 4 | 9.808412784 | 11.083 | air | asphere |
| 5 | -22.23957933 | 18.543 | 1.661 / 20.4 | element 3, asphere |
| 6 | -16.49527087 | 10.985 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 9.376861898 | 3.18 | 1.544 / 55.96 | element 4, asphere |
| 9 | -16.23510379 | 0.206 | air | asphere |
| 10 | -114.5421146 | 0.791 | 1.661 / 20.4 | element 5, asphere |
| 11 | 9.563609462 | 2.887 | air | asphere |
| 12 | 9.045898987 | 6.662 | 1.544 / 55.96 | element 6, asphere |
| 13 | -9.691306405 | 0.054 | air | asphere |
| 14 | -11.87553042 | 6.431 | 1.661 / 20.4 | element 7, asphere |
| 15 | 34.44110767 | 0.371 | air | asphere |
| 16 | infinity | 1 | 1.517 / 64.2 |  |
| 17 | infinity | 1.003 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.9975224 | -2.387843E-07 | -9.00776E-11 |
| 2 | 0 | 1.274951E-05 | 1.049945E-14 |
| 3 | 0 | 1.556386E-05 | -2.483334E-08 |
| 4 | 0 | -4.325904E-05 | 5.353425E-07 |
| 5 | 0 | -4.892141E-05 | 8.138875E-09 |
| 6 | -0.4664872 | 2.087611E-05 | 1.714768E-08 |
| 8 | -0.7838298 | -4.859413E-06 | -9.118292E-07 |
| 9 | 0 | 3.566666E-04 | -2.404659E-06 |
| 10 | 0 | 3.477982E-04 | -9.151681E-07 |
| 11 | 0 | 4.569773E-05 | -6.601746E-07 |
| 12 | 0 | -1.495308E-04 | -6.431152E-07 |
| 13 | 0 | 1.674443E-04 | 3.427121E-06 |
| 14 | 0 | -1.968512E-04 | 3.082871E-06 |
| 15 | 0 | -3.70816E-04 | 1.086579E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67135 | mm | 0.0147 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -58.81 | mm | 0.47 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.875 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 41.799 | mm | 0.334 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.39 | mm | 0.0911 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.204 | mm | 0.106 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.803 | mm | 0.0784 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -12.547 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 6 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element3` (calculated 42.2896), `f_element5` (calculated -13.3197),
  `f_element7` (calculated -12.66): patent's element focal lengths are at 555 nm, the table index is
  at the d line (about 1% difference).
