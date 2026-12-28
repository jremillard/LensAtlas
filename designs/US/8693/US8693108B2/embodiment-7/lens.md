# Miniature camera lens, 5 elements, 2.92 mm, f/2.28

- lens: US8693108B2/embodiment-7
- source: US8693108B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.28
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.92 mm at f/2.28, with a half field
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
| 1 | infinity | -0.102 | air | stop |
| 2 | 1.496 | 0.638 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.165 | 0.213 | air | asphere |
| 4 | -1.459 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.849 | 0.171 | air | asphere |
| 6 | -18.182 | 0.333 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.95 | 0.148 | air | asphere |
| 8 | -1.93 | 0.514 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.662 | 0.122 | air | asphere |
| 10 | 4.889 | 0.343 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.653 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3333 | 1.5671E-02 | 8.3816E-02 | -8.9932E-01 | 2.5999E+00 | -4.0854E+00 | 1.3267E+00 |
| 3 | -1 | -1.8468E-01 | -3.1972E-01 | 2.2078E-01 | -1.3224E+00 | 2.1945E+00 | -1.1185E+00 |
| 4 | -0.51768 | -2.0547E-02 | -8.4865E-02 | -9.9669E-01 | 1.3953E+00 | 7.3399E-01 | -7.7139E-01 |
| 5 | -56.222 | -7.7578E-02 | 4.4681E-01 | -6.9518E-01 | -3.979E-01 | 1.7484E+00 | -1.2317E+00 |
| 6 | -90 | -1.5529E-01 | 2.5957E-01 | -1.6323E+00 | 4.25E+00 | -7.1276E+00 | 4.1872E+00 |
| 7 | 18.666 | -2.2486E-01 | -3.8789E-01 | 1.3174E+00 | -1.7764E+00 | 9.1223E-01 | 2.4881E-02 |
| 8 | 0.19126 | -9.9754E-02 | -3.7898E-01 | 5.1674E-01 | 9.4753E-01 | -1.4846E+00 | 5.2377E-01 |
| 9 | -3.8675 | -3.4289E-01 | 5.0819E-01 | -9.5457E-01 | 1.4062E+00 | -9.0104E-01 | 2.0137E-01 |
| 10 | -90 | -2.2832E-01 | 3.1804E-02 | 8.9725E-02 | -8.8546E-02 | 3.4591E-02 | -4.7645E-03 |
| 11 | -5.1884 | -2.0419E-01 | 1.5142E-01 | -8.8758E-02 | 3.2327E-02 | -6.7679E-03 | 6.0782E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.1 | mm | 0.129 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
