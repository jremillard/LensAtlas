# Miniature camera lens, 4 elements, 1.321 mm, f/2

- lens: US11614599B2/embodiment-3
- source: US11614599B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.321
- f_number: 2
- half_field_deg: 37.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.321 mm at
f/2, with a half field of 37.49 degrees.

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
- Half field: 37.4926 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop |
| 2 | 0.622944458 | 0.256 | 1.535 / 56.27 | element 1, asphere |
| 3 | 4.031994408 | 0.029 | air | asphere |
| 4 | infinity | 0.136 | air |  |
| 5 | -0.924041418 | 0.259 | 1.535 / 56.27 | element 2, asphere |
| 6 | -0.354752433 | 0.05 | air | asphere |
| 7 | -0.245490266 | 0.17 | 1.642 / 22.46 | element 3, asphere |
| 8 | -0.418477027 | 0.025 | air | asphere |
| 9 | 0.505054153 | 0.17 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.39450852 | 0.165 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.85921 | 5.599856E+00 | -6.372193E+01 | 8.804139E+02 | -1.027121E+04 | 8.147728E+04 | -3.756482E+05 | 7.102846E+05 |
| 3 | -0.2548739 | -7.247753E-01 | 7.51125E+00 | -2.827608E+02 | 2.944985E+03 | -1.379222E+04 | -3.982158E+04 | 3.582618E+05 |
| 5 | -25.75272 | -6.021683E+00 | 3.594659E+01 | -4.507293E+02 | 4.614342E+03 | -3.469052E+04 | 1.008579E+05 | -2.484966E+04 |
| 6 | -1.792746 | 3.558782E+00 | 2.173699E+00 | -2.187654E+03 | 4.3149E+04 | -3.669063E+05 | 1.448955E+06 | -2.190597E+06 |
| 7 | -3.1715 | 6.155732E+00 | -1.169016E+02 | -5.718201E+02 | 3.154356E+04 | -3.159463E+05 | 1.326918E+06 | -2.116712E+06 |
| 8 | -0.7701317 | 5.661774E+00 | -7.024593E+01 | 1.149627E+02 | 4.615139E+03 | -3.836392E+04 | 1.210188E+05 | -1.376613E+05 |
| 9 | -16.15665 | 9.405843E-02 | -1.207976E+02 | 1.314207E+03 | -6.850492E+03 | 1.948933E+04 | -2.938333E+04 | 1.884324E+04 |
| 10 | -4.031948 | -5.707877E+00 | 2.241881E+01 | -4.354937E+01 | -5.439969E+00 | 1.811404E+02 | -3.140455E+02 | 1.797143E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32075 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.339 | mm | 0.0107 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.926 | mm | 0.00741 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.494 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.036 | mm | 0.0563 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The image height HOI is not printed directly; HOS = 1.78051 and HOS/HOI = 1.73201 give about 1.028
  mm.
