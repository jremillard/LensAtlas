# Miniature camera lens, 5 elements, 6.65 mm, f/2.4

- lens: US11668897B2/example-5
- source: US11668897B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.65
- f_number: 2.4
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 6.65 mm at f/2.4, with a half field of 17
degrees.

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
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7053 | air | stop |
| 2 | 1.5967 | 1.2496 | 1.553 / 71.68 | element 1, asphere |
| 3 | 33.3277 | 0.2521 | air | asphere |
| 4 | 6.0623 | 0.2477 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.1728 | 0.2488 | air | asphere |
| 6 | infinity | 0.1074 | air |  |
| 7 | -4.6767 | 0.2954 | 1.544 / 55.93 | element 3, asphere |
| 8 | 39.9121 | 1.5394 | air | asphere |
| 9 | -3.0975 | 0.5562 | 1.671 / 19.24 | element 4, asphere |
| 10 | -1.6769 | 0.05 | air | asphere |
| 11 | -1.4263 | 0.4622 | 1.544 / 55.93 | element 5, asphere |
| 12 | -2.7505 | 0.3378 | air | asphere |
| 13 | infinity | 0.15 | 1.517 / 64.2 |  |
| 14 | infinity | 0.3531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2993287 | 6.259075E-03 | 1.174577E-04 | 3.0622E-03 | -2.99347E-03 | 3.053835E-03 | -1.578821E-03 | 3.869714E-04 |
| 3 | 772.9032 | 2.524343E-02 | -2.649986E-02 | 2.286253E-02 | 1.514331E-02 | -4.287403E-02 | 3.212661E-02 | -8.721007E-03 |
| 4 | 30.04544 | 6.142613E-02 | -2.125678E-01 | 6.390484E-01 | -1.093924E+00 | 1.132286E+00 | -6.532461E-01 | 1.440913E-01 |
| 5 | -6.022994 | 1.959549E-01 | -1.608282E-01 | 7.269702E-01 | -8.59385E-01 | 7.220313E-01 | 0 | 0 |
| 7 | 17.01593 | 1.972495E-01 | -3.070258E-01 | 1.398008E+00 | -3.625653E+00 | 5.874732E+00 | -5.108716E+00 | 1.940676E+00 |
| 8 | 15.37042 | 1.963711E-01 | -1.952209E-01 | 7.963674E-01 | -2.282754E+00 | 3.745727E+00 | -3.360381E+00 | 1.253868E+00 |
| 9 | 3.416329 | 3.475315E-03 | -2.582578E-02 | 3.29994E-02 | -8.884073E-02 | 9.145893E-02 | -4.081038E-02 | 7.029621E-03 |
| 10 | -0.06036756 | 1.310022E-01 | -1.694098E-01 | 1.464962E-01 | -1.028146E-01 | 5.426354E-02 | -1.763465E-02 | 2.513548E-03 |
| 11 | -1.593132 | 1.658169E-01 | -2.381306E-01 | 2.318782E-01 | -1.195523E-01 | 3.20153E-02 | -4.176443E-03 | 2.062422E-04 |
| 12 | -5.145115 | -1.576763E-02 | -2.371508E-02 | 4.564066E-02 | -2.677545E-02 | 7.494052E-03 | -1.09475E-03 | 6.868743E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.65 | mm | 0.0266 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.0 deg | 2.06 | mm | 0.0412 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
