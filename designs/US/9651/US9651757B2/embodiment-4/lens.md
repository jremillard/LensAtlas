# Miniature camera lens, 5 elements, 3.688 mm, f/2.05

- lens: US9651757B2/embodiment-4
- source: US9651757B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.688
- f_number: 2.05
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.688 mm at
f/2.05, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.661715 | 0.613259 | 1.535 / 56.1 | element 1, stop, asphere |
| 3 | 9.5 | 0.03841 | air | asphere |
| 4 | 4.410298 | 0.3 | 1.643 / 22.5 | element 2, asphere |
| 5 | 2.095114 | 0.3 | air | asphere |
| 6 | 2.565918 | 0.333326 | 1.535 / 56.1 | element 3, asphere |
| 7 | 4.292405 | 0.502411 | air | asphere |
| 8 | -2.11857 | 0.471949 | 1.535 / 56.1 | element 4, asphere |
| 9 | -0.92632 | 0.158316 | air | asphere |
| 10 | 4.440027 | 0.502104 | 1.535 / 56.1 | element 5, asphere |
| 11 | 0.963795 | 0.340348 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.709877 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.64626 | 1.40603E-01 | -9.40997E-02 | -1.1317E-02 | 1.87365E-01 | -4.06461E-01 | 3.99062E-01 | -2.29569E-01 |
| 3 | -37.4029 | -2.43992E-01 | 6.85672E-01 | -7.86656E-01 | -7.48882E-01 | 2.37324E+00 | -1.9376E+00 | 5.4709E-01 |
| 4 | -108.126 | -1.05391E-01 | 3.72195E-01 | 1.79723E-01 | -2.21677E+00 | 3.53652E+00 | -2.28768E+00 | 5.41358E-01 |
| 5 | -10.153 | -1.39433E-02 | 3.0469E-01 | -4.48499E-01 | 6.08376E-01 | -8.55515E-01 | 8.3662E-01 | -3.2394E-01 |
| 6 | -20.731 | -4.00093E-02 | 6.41498E-02 | -8.91312E-01 | 2.41287E+00 | -3.28858E+00 | 2.2524E+00 | -5.89713E-01 |
| 7 | 10.198 | -5.81996E-02 | -1.53316E-01 | 1.52353E-01 | -2.37631E-01 | 2.42492E-01 | -1.60049E-01 | 5.73563E-02 |
| 8 | 1.28599 | 1.7835E-01 | -4.57068E-01 | 1.65829E+00 | -4.08668E+00 | 6.41709E+00 | -6.35179E+00 | 3.79979E+00 |
| 9 | -3.10422 | -2.2301E-02 | -1.886E-01 | 7.08455E-01 | -1.22197E+00 | 1.28265E+00 | -8.06529E-01 | 2.93593E-01 |
| 10 | -82.1767 | -2.04418E-01 | 2.01606E-01 | -2.03429E-01 | 1.48407E-01 | -6.64032E-02 | 1.81506E-02 | -2.98191E-03 |
| 11 | -6.39094 | -1.28257E-01 | 8.64602E-02 | -4.9827E-02 | 1.96872E-02 | -5.28849E-03 | 9.72957E-04 | -1.21454E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.85201E-02 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.24581E+00 | 1.71017E-01 |
| 9 | -5.70956E-02 | 4.59424E-03 |
| 10 | 2.71548E-04 | -1.05608E-05 |
| 11 | 9.53845E-06 | -3.5466E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68765 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65523 | mm | 0.0292 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.4933 | mm | 0.0519 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.1432 | mm | 0.0891 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.69636 | mm | 0.0216 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.41708 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
