# Miniature camera lens, 5 elements, 3.28 mm, f/2.45

- lens: US8456758B1/embodiment-9
- source: US8456758B1
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.28
- f_number: 2.45
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.28 mm at f/2.45, with a half field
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
| 1 | infinity | -0.205 | air | stop |
| 2 | 1.13569 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 3 | -34.3835 | 0.074 | air | asphere |
| 4 | -2.85496 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -73.8007 | 0.327 | air | asphere |
| 6 | -5.5602 | 0.278 | 1.64 / 23.3 | element 3, asphere |
| 7 | -14.1374 | 0.224 | air | asphere |
| 8 | -2.12979 | 0.589 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.88509 | 0.417 | air | asphere |
| 10 | -4.0468 | 0.294 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.48643 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.71618 | 4.89303E-01 | -5.75416E-01 | 7.11509E-01 | -1.0752E-01 | -5.19252E-01 | -3.31404E-01 |
| 3 | -1 | -2.83195E-02 | 1.68704E-01 | -6.96165E-01 | 1.2754E+00 | -3.04364E+00 | 2.22908E+00 |
| 4 | -29.3625 | -7.91882E-03 | 2.39929E-01 | 3.19513E-01 | -4.18495E+00 | 7.91997E+00 | -4.23425E+00 |
| 5 | -1 | 1.40019E-01 | -1.58898E-01 | 8.8356E-01 | -2.95859E+00 | 2.84703E+00 | 5.61982E-01 |
| 6 | -1 | -4.91558E-01 | -4.39247E-01 | 6.27747E-01 | -1.2178E+00 | 3.66405E-01 | 0 |
| 7 | -46.9415 | -3.00205E-01 | -1.6887E-01 | 4.02245E-01 | -2.3546E-01 | 3.70499E-01 | 0 |
| 8 | 1.64064 | 4.39347E-02 | 1.91442E-01 | -8.11899E-01 | 1.47733E+00 | -1.12877E+00 | 2.90808E-01 |
| 9 | -3.54633 | -2.02776E-01 | 3.76216E-01 | -4.30665E-01 | 3.24432E-01 | -1.19466E-01 | 8.89852E-03 |
| 10 | -11.6602 | -4.66138E-02 | -5.16789E-02 | 4.11455E-02 | -5.25894E-03 | -1.70488E-03 | 4.03136E-04 |
| 11 | -10.3648 | -1.0041E-01 | 3.94261E-02 | -1.93793E-02 | 7.10674E-03 | -1.54403E-03 | 1.51501E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.28 | mm | 0.0131 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.65 | mm | 0.0372 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.51 | mm | 0.116 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.96 | mm | 0.0157 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
