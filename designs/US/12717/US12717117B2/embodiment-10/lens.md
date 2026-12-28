# Miniature camera lens, 6 elements, 2.37 mm, f/2.41

- lens: US12717117B2/embodiment-10
- source: US12717117B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 2.41
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.37 mm at f/2.41, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.113 | air | stop |
| 2 | -1.0472 | 0.673 | 1.545 / 56.1 | element 1, asphere |
| 3 | -1.2221 | 0.073 | air | asphere |
| 4 | -2.0904 | 0.8 | 1.544 / 56 | element 2, asphere |
| 5 | -1.2765 | 0.09 | air | asphere |
| 6 | infinity | 0.01 | air |  |
| 7 | infinity | 2.94 | 1.835 / 42.7 |  |
| 8 | infinity | 0.01 | air |  |
| 9 | infinity | 0.279 | air |  |
| 10 | -3.2483 | 0.22 | 1.686 / 18.4 | element 3, asphere |
| 11 | 4.4694 | 0.099 | air | asphere |
| 12 | 5.4759 | 1.044 | 1.544 / 56 | element 4, asphere |
| 13 | -3.2501 | 0.1 | air | asphere |
| 14 | -16.7187 | 0.847 | 1.544 / 56 | element 5, asphere |
| 15 | -1.2008 | 0.03 | air | asphere |
| 16 | 2.2947 | 0.597 | 1.534 / 55.9 | element 6, asphere |
| 17 | 1.14 | 0.592 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.2 |  |
| 19 | infinity | 0.087 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.40617 | -1.402838E-01 | 2.5641056E+00 | -1.915939E+01 | 7.5382612E+01 | -1.4550756E+02 | 1.0550909E+02 | 0 |
| 3 | -8.97412 | 5.1510054E-01 | -5.5796486E-01 | 5.4370894E-01 | -1.2053294E+00 | 1.1068161E+00 | -3.7491723E-01 | 0 |
| 4 | -69.3632 | 1.7492311E-01 | -7.6061001E-02 | 2.1841895E-01 | -4.3569172E+00 | 1.0599514E+01 | -9.1178826E+00 | 0 |
| 5 | 0.21818 | 4.5328209E-02 | -1.4702397E-01 | 5.7304092E-01 | -1.1474699E+00 | 1.1415094E+00 | -4.9977905E-01 | 0 |
| 10 | -14.8348 | -4.2882223E-02 | 1.89353E-02 | 2.0207189E-01 | -3.1144535E-01 | 2.2980556E-01 | -9.9563389E-02 | 2.4585514E-02 |
| 11 | -1.60163 | -1.9936306E-02 | -5.6930878E-02 | 1.2856931E-01 | -6.6761576E-02 | 2.441846E-03 | 6.6455393E-03 | -1.3637565E-03 |
| 12 | -4.72293 | 4.012287E-02 | -8.1622041E-02 | 1.010088E-01 | -5.6924297E-02 | 1.6143591E-02 | -2.1244427E-03 | 8.8163231E-05 |
| 13 | -1.20765 | 2.4621764E-02 | 9.7443875E-03 | -1.0490761E-03 | -9.2135965E-03 | 4.8268465E-03 | -6.6442727E-04 | 0 |
| 14 | -90 | 7.9769202E-02 | 4.9274195E-02 | -1.383586E-01 | 1.1714588E-01 | -5.3127334E-02 | 1.3597877E-02 | -1.8555862E-03 |
| 15 | -2.89251 | 6.4735111E-03 | 1.0524632E-01 | -1.3069146E-01 | 8.1499735E-02 | -2.4728699E-02 | 3.2365981E-03 | -6.9557355E-05 |
| 16 | -0.480077 | -2.683436E-01 | 5.9272735E-02 | 4.8194056E-02 | -3.6143959E-02 | 1.0623172E-02 | -1.5262554E-03 | 8.7373344E-05 |
| 17 | -5.74303 | -3.3646448E-01 | 1.5879557E-01 | -1.2937976E-02 | -2.15184E-02 | 1.1370039E-02 | -2.7198137E-03 | 3.3556734E-04 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 10 | -2.6780496E-03 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 1.0527554E-04 |
| 15 | -1.2918826E-05 |
| 16 | 0 |
| 17 | -1.7175834E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 37.59 | mm | 0.301 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
