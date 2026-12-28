# Wide-angle lens, 5 elements, 3.011 mm, f/1.8

- lens: US9625676B2/embodiment-5
- source: US9625676B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.011
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.011 mm at
f/1.8, with a half field of 50 degrees.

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
| 1 | 2.4416 | 1.33397 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.09283 | 3.810457 | air | asphere |
| 3 | infinity | -0.41658 | air | stop |
| 4 | 2.56144 | 0.659919 | 1.565 / 58 | element 2, asphere |
| 5 | 9.73013 | 0.372345 | air | asphere |
| 6 | 3.99328 | 0.529426 | 1.565 / 58 | element 3, asphere |
| 7 | 14.92539 | 0.47637 | air | asphere |
| 8 | 11.5211 | 0.692245 | 1.565 / 58 | element 4, asphere |
| 9 | -2.30886 | 0.054224 | air | asphere |
| 10 | -2.89407 | 0.611606 | 1.65 / 21.4 | element 5, asphere |
| 11 | -11.6204 | 0.1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 2.474366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.633536 | 1.835E-03 | 6.33517E-06 | -5.90072E-06 | -2.01256E-05 | 2.06146E-06 | -6.12583E-08 |
| 2 | -0.935763 | 5.22219E-02 | 3.32192E-03 | 2.61514E-03 | -4.78696E-04 | 6.37064E-05 | -2.30897E-05 |
| 4 | -1.728443 | 1.2277E-02 | 1.16552E-02 | -7.35894E-03 | 3.87301E-03 | -8.89768E-04 | 1.97479E-04 |
| 5 | 43.837899 | -2.04941E-02 | 8.68459E-03 | 2.72904E-03 | -4.3212E-03 | 1.49485E-03 | 1.52558E-04 |
| 6 | -9.817479 | -4.52849E-02 | -1.36907E-03 | -7.35731E-03 | -2.86084E-03 | 1.29334E-03 | -3.80275E-04 |
| 7 | 50 | -7.07231E-02 | -4.31754E-02 | 4.38191E-02 | -3.64585E-02 | 1.6303E-02 | -3.00154E-03 |
| 8 | 27.184647 | -4.81626E-02 | 7.42561E-03 | -3.41505E-02 | 9.88966E-03 | 6.24004E-03 | -2.16587E-03 |
| 9 | -10.091811 | -4.92108E-02 | -1.74474E-03 | -1.03425E-02 | 3.72855E-03 | 1.55483E-03 | -5.13262E-04 |
| 10 | 0.978597 | 1.13572E-02 | -2.74352E-02 | -3.40823E-03 | 1.3962E-02 | -6.97756E-03 | 1.15755E-03 |
| 11 | -47.502995 | -7.47558E-03 | 2.1401E-03 | -6.222E-04 | 2.29905E-05 | 6.1449E-05 | -7.98545E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.011 | mm | 0.012 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.78209 | mm | 0.0463 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.93639 | mm | 0.0475 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.45354 | mm | 0.0756 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.45615 | mm | 0.0276 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.04763 | mm | 0.0484 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element5` (calculated -6.0974): element focal length computed at the 555 nm
  reference wavelength while the 1.65/21.4 index is a d-line value (about 0.8-0.9%).
- **Doubtful value** `ih` (calculated 3.66244): the printed height may be that of the image sensor,
  or a rounded field angle.
