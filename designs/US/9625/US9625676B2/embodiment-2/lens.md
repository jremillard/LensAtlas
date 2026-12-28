# Wide-angle lens, 5 elements, 3.034 mm, f/1.4

- lens: US9625676B2/embodiment-2
- source: US9625676B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.034
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.034 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.25671 | 0.618596 | 1.514 / 56.8 | element 1, asphere |
| 2 | 2.17695 | 3.59367 | air | asphere |
| 3 | infinity | -0.45087 | air | stop |
| 4 | 3.19998 | 0.991506 | 1.565 / 58 | element 2, asphere |
| 5 | -12.1921 | 0.861099 | air | asphere |
| 6 | -9.57302 | 1.688494 | 1.565 / 58 | element 3, asphere |
| 7 | -2.0807 | 0.05 | air | asphere |
| 8 | -13.9663 | 1.241209 | 1.565 / 58 | element 4, asphere |
| 9 | -3.8856 | 0.752472 | air | asphere |
| 10 | -2.31282 | 0.65747 | 1.65 / 21.4 | element 5, asphere |
| 11 | 40.0241 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.345892 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.063097 | 4.12857E-03 | 5.33E-04 | 2.08672E-05 | -1.77706E-05 | 1.65599E-06 | -6.41659E-08 |
| 2 | -0.636011 | 1.6609E-02 | 2.43633E-04 | 1.70214E-03 | -2.0968E-04 | -2.31553E-05 | 1.01291E-05 |
| 4 | -7.332739 | 3.00766E-02 | -2.13E-03 | -4.10871E-04 | 1.91916E-03 | -9.57323E-04 | 1.97822E-04 |
| 5 | 45.57282 | 1.27111E-02 | -1.58547E-02 | 2.10022E-02 | -9.79115E-03 | 1.45551E-03 | 1.89281E-04 |
| 6 | 34.992378 | -3.29444E-02 | 3.31871E-03 | -2.37243E-03 | -2.06193E-03 | 1.32959E-03 | -3.78323E-04 |
| 7 | -2.916895 | -1.62332E-02 | -1.77972E-03 | -3.01884E-04 | -4.77616E-06 | 1.31363E-05 | -5.31158E-06 |
| 8 | -2.334474 | 8.85524E-03 | -8.44266E-04 | -3.31823E-05 | -1.87263E-05 | -1.96543E-06 | -2.41878E-07 |
| 9 | 0.825039 | -2.94779E-03 | 3.34787E-03 | -6.01739E-05 | -5.79147E-05 | -6.75657E-06 | 1.13576E-06 |
| 10 | -0.308735 | 1.19059E-03 | 8.34248E-04 | 1.02036E-04 | -1.5549E-05 | -1.52727E-06 | 2.97845E-07 |
| 11 | -50 | -4.42662E-06 | -8.12234E-04 | 3.48047E-05 | 3.45577E-06 | 1.49766E-07 | -2.61195E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0344 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.61357 | mm | 0.0769 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.57882 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.33703 | mm | 0.0347 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.09303 | mm | 0.0727 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.31548 | mm | 0.0265 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -3.34335): element focal length computed at the 555 nm
  reference wavelength while the 1.65/21.4 index is a d-line value (about 0.8-0.9%).
