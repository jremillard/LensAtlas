# Camera lens, 5 elements, 10.02 mm, f/2.68

- lens: US10288845B2/embodiment-2
- source: US10288845B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.02
- f_number: 2.68
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.02 mm at f/2.68, with a half field of 14.5 degrees.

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
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.597 | 1.874 | 1.545 / 56 | element 1, asphere |
| 2 | 53.838 | 0.05 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | -3.926 | 0.291 | 1.634 / 23.8 | element 2, asphere |
| 5 | 28.648 | 0.11 | air | asphere |
| 6 | 4.084 | 0.481 | 1.544 / 56 | element 3, asphere |
| 7 | 6.276 | 0.365 | air | asphere |
| 8 | 48.175 | 0.378 | 1.544 / 56 | element 4, asphere |
| 9 | 4.257 | 0.401 | air | asphere |
| 10 | 2.254 | 0.509 | 1.66 / 20.4 | element 5, asphere |
| 11 | 3.139 | 0.54 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.846 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22387 | -1.1844E-03 | 8.965E-04 | -9.9354E-04 | 2.7945E-04 | -4.32E-05 | -3.2271E-06 | 7.4228E-07 |
| 2 | -99 | -5.5147E-02 | 1.0353E-01 | -8.4575E-02 | 3.5312E-02 | -8.0573E-03 | 9.7954E-04 | -5.34E-05 |
| 4 | -34.292 | -2.2394E-02 | 1.1436E-01 | -8.3448E-02 | 2.3983E-02 | -3.1632E-04 | -1.0612E-03 | 1.4247E-04 |
| 5 | 26.466 | 1.4965E-01 | -3.8202E-01 | 7.6172E-01 | -7.6231E-01 | 4.0631E-01 | -1.0981E-01 | 1.1993E-02 |
| 6 | 4.1079 | 6.2194E-02 | -4.3677E-01 | 9.6167E-01 | -1.0252E+00 | 5.7965E-01 | -1.6583E-01 | 1.899E-02 |
| 7 | 8.967 | -5.2803E-02 | 6.5043E-02 | 1.6198E-01 | -3.9344E-01 | 3.2123E-01 | -1.1418E-01 | 1.4912E-02 |
| 8 | -81.833 | -2.5325E-01 | 7.1744E-01 | -9.5997E-01 | 6.8505E-01 | -2.6653E-01 | 5.2346E-02 | -4.2258E-03 |
| 9 | -76.867 | -1.9064E-01 | 6.4713E-01 | -9.5878E-01 | 7.9449E-01 | -3.7686E-01 | 9.44E-02 | -9.6228E-03 |
| 10 | -8.9795 | -6.1526E-02 | 1.8007E-01 | -2.4061E-01 | 1.8256E-01 | -7.8712E-02 | 1.7851E-02 | -1.6526E-03 |
| 11 | -2.499 | -6.8085E-02 | 1.001E-01 | -1.2215E-01 | 9.2765E-02 | -4.0429E-02 | 9.2428E-03 | -8.5972E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.02 | mm | 0.0401 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.95 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.61 | mm | 0.0689 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.86 | mm | 0.0789 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
