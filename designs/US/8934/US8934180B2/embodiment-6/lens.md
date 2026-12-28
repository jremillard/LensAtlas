# Miniature camera lens, 5 elements, 2.26 mm, f/2.85

- lens: US8934180B2/embodiment-6
- source: US8934180B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.26
- f_number: 2.85
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.26 mm at f/2.85, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.028 | air | stop |
| 2 | 1.368 | 0.41 | 1.542 / 62.9 | element 1, asphere |
| 3 | -6.314 | 0.127 | air | asphere |
| 4 | -2.827 | 0.308 | 1.565 / 55 | element 2, asphere |
| 5 | -1.443 | 0.118 | air | asphere |
| 6 | -0.788 | 0.256 | 1.639 / 23.5 | element 3, asphere |
| 7 | -1.523 | 0.225 | air | asphere |
| 8 | -3.699 | 0.264 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.793 | 0.03 | air | asphere |
| 10 | 1.08 | 0.559 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.657 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.7098 | 1.3437E-01 | -6.9821E-01 | 1.0554E+00 | -1.2818E+01 | 1.6224E+00 | -7.8089E+00 | 0 |
| 3 | -1 | -5.7203E-01 | -1.8638E+00 | 2.2807E+00 | -9.906E+00 | -1.4043E+01 | 1.4678E+01 | 0 |
| 4 | 15.418 | -7.1061E-01 | -9.3307E-02 | -1.5228E+01 | 6.0044E+01 | -1.6619E+02 | 1.6411E+02 | 0 |
| 5 | -14.018 | -1.3492E+00 | 6.2996E-01 | -7.2984E-01 | 2.6396E+00 | 8.8958E-01 | -3.3228E+00 | 0 |
| 6 | -1.2184 | -1.4665E+00 | 3.1491E+00 | -1.7416E+00 | 1.3695E+01 | -3.5017E+01 | 2.6616E+01 | 0 |
| 7 | -8.1479 | -9.704E-01 | 1.7705E+00 | -3.7644E-01 | -9.1882E-01 | 1.2299E+00 | 1.5313E-01 | 0 |
| 8 | -13.903 | 1.8E+00 | -6.7271E+00 | 1.607E+01 | -2.7548E+01 | 2.665E+01 | -1.0938E+01 | 0 |
| 9 | 0.52707 | 1.6889E+00 | -2.4898E+00 | 1.1331E+00 | 7.8596E-01 | -1.0965E+00 | 4.4055E-01 | -6.4589E-02 |
| 10 | -1.6875 | -1.0165E+00 | 1.7134E+00 | -1.9326E+00 | 1.3979E+00 | -5.8205E-01 | 1.2541E-01 | -1.4842E-02 |
| 11 | -4.8549 | -3.7038E-01 | 4.884E-01 | -4.9057E-01 | 2.9742E-01 | -1.0368E-01 | 1.9102E-02 | -1.487E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.96 | mm | 0.0237 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
