# Miniature camera lens, 5 elements, 3.22 mm, f/2.5

- lens: US8514501B2/table-9
- source: US8514501B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.5
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.22 mm at f/2.5, with a half field
of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.143 | air | stop |
| 2 | 1.31125 | 0.492 | 1.535 / 56.3 | element 1, asphere |
| 3 | -9.6851 | 0.12 | air | asphere |
| 4 | -2.74442 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -18.5587 | 0.249 | air | asphere |
| 6 | -38.6435 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.3795 | 0.231 | air | asphere |
| 8 | -3.696 | 0.794 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.6983 | 0.197 | air | asphere |
| 10 | -7.2547 | 0.275 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.84075 | 0.6 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.11618 | 4.85865E-01 | -8.88249E-01 | 1.29047E+00 | -7.86516E-01 | -1.09451E+00 | 1.89615E-01 | 0 |
| 3 | 1 | -4.46471E-03 | -1.80016E-01 | -2.04799E-01 | 9.62485E-02 | -1.78134E+00 | 1.41639E+00 | 0 |
| 4 | -14.7997 | 8.77605E-02 | -2.88835E-01 | 7.07062E-01 | -3.41754E+00 | 5.78208E+00 | -4.51671E+00 | 0 |
| 5 | -20 | 3.34938E-02 | -1.89409E-01 | 3.78265E-01 | -1.94826E+00 | 3.11793E+00 | -2.86152E+00 | 0 |
| 6 | -20 | -6.93061E-01 | 4.94929E-01 | -2.34458E+00 | 3.96454E+00 | -2.6528E+00 | 0 | 0 |
| 7 | -1 | -5.50908E-01 | 1.09741E+00 | -3.45513E+00 | 7.76097E+00 | -9.78982E+00 | 6.8329E+00 | -1.94473E+00 |
| 8 | -9.41016 | -1.7031E-01 | 4.67436E-01 | -1.06054E+00 | 1.44136E+00 | -9.85182E-01 | 2.37541E-01 | 0 |
| 9 | -3.6769 | -3.27603E-01 | 4.2894E-01 | -4.79851E-01 | 3.30467E-01 | -9.07311E-02 | 0 | 0 |
| 10 | 0 | -2.64346E-01 | 1.18428E-01 | -1.78698E-02 | -3.07968E-02 | 2.57299E-02 | -5.31402E-03 | 0 |
| 11 | -7.08589 | -2.258E-01 | 1.55789E-01 | -8.75765E-02 | 3.04151E-02 | -5.97045E-03 | 5.15343E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.11 | mm | 0.0409 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.75 | mm | 0.078 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
