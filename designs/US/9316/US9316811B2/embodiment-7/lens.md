# Miniature camera lens, 6 elements, 4.87 mm, f/2.2

- lens: US9316811B2/embodiment-7
- source: US9316811B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.87
- f_number: 2.2
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.87 mm at f/2.2, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 1.883 | 0.9 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.691 | 0.051 | air | asphere |
| 4 | -4.373 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 39.361 | 0.232 | air | asphere |
| 6 | 5.086 | 0.32 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.658 | 0.327 | air | asphere |
| 8 | -11.974 | 0.3 | 1.607 / 26.6 | element 4, asphere |
| 9 | -6.11 | 0.243 | air | asphere |
| 10 | -45.12 | 0.76 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.153 | 0.262 | air | asphere |
| 12 | 2.884 | 0.99 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.112 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.032438 | -6.2195E-03 | -1.3335E-02 | 3.5457E-02 | -6.6414E-02 | 5.0415E-02 | -1.8547E-02 | 1.811E-03 |
| 3 | -1 | -7.3281E-02 | 1.3322E-01 | -1.9143E-01 | 2.0456E-01 | -1.4194E-01 | 3.9229E-02 | -5.4533E-04 |
| 4 | -66.366 | -1.0905E-01 | 3.5754E-01 | -5.3415E-01 | 5.3813E-01 | -3.0868E-01 | 7.3675E-02 | -1.0706E-03 |
| 5 | -1 | 2.0799E-02 | 5.2065E-02 | 2.4438E-02 | -1.5204E-01 | 1.7926E-01 | -6.506E-02 | 1.9299E-03 |
| 6 | -21.886 | -6.3093E-02 | -6.4467E-02 | 1.7759E-01 | -2.7425E-01 | 2.2545E-01 | -6.0702E-02 | 6.8547E-05 |
| 7 | -1 | -5.3398E-02 | 2.5324E-02 | -1.61E-02 | -1.6767E-01 | 3.2854E-01 | -2.3545E-01 | 6.3236E-02 |
| 8 | -1.1582 | -1.608E-03 | 2.8309E-01 | -9.4995E-01 | 1.4777E+00 | -1.2754E+00 | 5.7667E-01 | -1.0829E-01 |
| 9 | -6.7431 | 1.3E-01 | -1.7086E-01 | 5.9361E-02 | 4.8313E-02 | -5.8002E-02 | 2.1456E-02 | -2.7278E-03 |
| 10 | -32.76 | 1.4526E-01 | -2.9868E-01 | 2.7178E-01 | -1.8089E-01 | 7.4614E-02 | -1.6386E-02 | 1.4919E-03 |
| 11 | -37.621 | 3.4965E-02 | -3.5036E-02 | 1.354E-02 | -3.5095E-03 | 6.03E-04 | -5.8112E-05 | 2.2646E-06 |
| 12 | -1.8133 | -1.3388E-01 | 5.8881E-02 | -1.6705E-02 | 2.9894E-03 | -3.17E-04 | 1.8081E-05 | -4.2558E-07 |
| 13 | -1.128 | -1.1126E-01 | 3.7732E-02 | -9.9372E-03 | 1.6638E-03 | -1.6431E-04 | 8.6248E-06 | -1.8189E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.87 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.04 | mm | 0.0483 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.94 | mm | 0.296 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.15 | mm | 0.161 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.45 | mm | 0.0676 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -26.67 | mm | 0.213 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
