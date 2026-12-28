# Miniature camera lens, 5 elements, 4.42 mm, f/3

- lens: US8451545B2/embodiment-5
- source: US8451545B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 3
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.42 mm at f/3, with a half
field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02048 | 0.582 | 1.535 / 56.3 | element 1, asphere |
| 2 | -15.3846 | 0.102 | air | asphere |
| 3 | infinity | -0.002 | air | stop |
| 4 | 5.6956 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.41272 | 0.583 | air | asphere |
| 6 | 9.99 | 0.462 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.4999 | 0.466 | air | asphere |
| 8 | -16.5353 | 0.852 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.80983 | 0.21 | air | asphere |
| 10 | -1.58154 | 0.282 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.49936 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.719 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.74067 | -1.98576E-02 | 1.21634E-03 | 3.83343E-02 | -7.59112E-02 | 1.57766E-02 | 3.22873E-02 |
| 2 | -50 | -4.93972E-02 | 1.05901E-01 | 1.46884E-01 | -3.06051E-01 | -4.48936E-01 | 8.52567E-01 |
| 4 | 9.98154 | -1.97437E-01 | 3.43247E-01 | -1.66052E-01 | -3.66354E-01 | 4.29155E-01 | -1.13058E-02 |
| 5 | 2.28059 | -2.07642E-01 | 2.31853E-01 | -2.27701E-01 | 7.82506E-02 | -2.15686E-02 | 2.9964E-02 |
| 6 | -20 | -8.69032E-02 | 5.67844E-04 | 4.69084E-02 | -4.08987E-02 | 1.51424E-02 | -4.6046E-03 |
| 7 | 16.9325 | -8.08105E-02 | 2.16401E-02 | -4.65644E-03 | 1.14028E-02 | -2.90845E-03 | 5.57775E-05 |
| 8 | -22.1184 | -7.26724E-02 | 2.91603E-02 | -1.78301E-02 | 1.15181E-03 | 1.31575E-03 | 2.11885E-04 |
| 9 | -3.85555 | -7.3042E-02 | 3.85631E-02 | -1.1084E-02 | 8.92508E-04 | 4.31774E-04 | -6.09681E-05 |
| 10 | -15.0109 | -3.56401E-02 | 3.39638E-03 | 1.76931E-03 | -2.08588E-04 | 8.51982E-06 | -2.28474E-06 |
| 11 | -14.5461 | -4.05237E-02 | 5.53437E-03 | -8.43406E-04 | 2.36937E-05 | 5.98748E-06 | 2.55234E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.8 | mm | 0.0544 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -51.14 | mm | 0.409 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
