# Wide-angle lens, 6 elements, 2.64 mm, f/2.25

- lens: US10025072B2/embodiment-8
- source: US10025072B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.25
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.64 mm at f/2.25, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.077 | air | stop |
| 2 | 1.518 | 0.391 | 1.545 / 56 | element 1, asphere |
| 3 | 3.642 | 0.18 | air | asphere |
| 4 | 22.08 | 0.366 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.491 | -0.2 | air | asphere |
| 6 | infinity | 0.365 | air |  |
| 7 | -2.687 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 8 | -16.95 | 0.102 | air | asphere |
| 9 | -1.86 | 0.47 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.646 | 0.03 | air | asphere |
| 11 | -1.029 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 12 | -1.079 | 0.03 | air | asphere |
| 13 | 1.65 | 0.42 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.592 | 0.65 | air | asphere |
| 15 | infinity | 0.175 | 1.517 / 64.2 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.3107 | -7.7362E-02 | -6.3465E-01 | 4.8446E+00 | -2.486E+01 | 5.924E+01 | -5.7298E+01 | 0 |
| 3 | -50.751 | 2.6838E-02 | -7.3598E-01 | 1.4763E+00 | -6.2637E+00 | 9.3229E+00 | -8.8763E+00 | 0 |
| 4 | -33.676 | -2.6954E-01 | 4.1394E-01 | -8.4159E+00 | 3.3983E+01 | -8.0356E+01 | 6.7577E+01 | 0 |
| 5 | -1.5304 | -2.2916E-01 | -1.4362E+00 | 4.6024E+00 | -1.3023E+01 | 1.879E+01 | -9.8957E+00 | 0 |
| 7 | -45.041 | -8.405E-01 | 4.817E-01 | -4.4411E+00 | 9.3953E+00 | -9.3574E-01 | -1.0726E+01 | 6.5498E+00 |
| 8 | -40.271 | -6.0893E-01 | 1.4348E+00 | -5.3489E+00 | 1.1012E+01 | -1.203E+01 | 6.5936E+00 | -1.3109E+00 |
| 9 | -3.7113 | -9.3342E-01 | 2.0066E+00 | -2.0333E+00 | 1.4775E+00 | -8.404E-01 | 2.9021E-01 | -4.0538E-02 |
| 10 | -2.2169 | -2.867E-01 | 2.867E-01 | -6.1866E-01 | 2.381E+00 | -2.983E+00 | 1.5435E+00 | -2.9189E-01 |
| 11 | -5.9844 | 7.9471E-01 | -1.0101E+00 | 6.4829E-01 | -2.5515E-01 | 6.2735E-02 | -9.8033E-03 | 7.5608E-04 |
| 12 | -10.435 | 6.6659E-01 | -7.9202E-01 | 4.8756E-01 | -1.8177E-01 | 4.0851E-02 | -5.0514E-03 | 2.5955E-04 |
| 13 | -3.1976 | -8.9828E-02 | -5.6615E-02 | 5.4938E-02 | -1.7911E-02 | 2.9654E-03 | -2.5137E-04 | 8.6487E-06 |
| 14 | -4.7838 | -7.3639E-02 | 5.1721E-03 | 4.5152E-03 | -1.859E-03 | 2.9627E-04 | -2.0775E-05 | 5.24E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.57 | mm | 0.0446 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.01 | mm | 0.208 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
