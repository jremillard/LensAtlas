# Camera lens, 6 elements, 12.22 mm, f/1.85

- lens: US12669682B2/embodiment-1
- source: US12669682B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.22
- f_number: 1.85
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 12.22 mm at f/1.85, with a half field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.564 | air | stop |
| 2 | 4.2381 | 1.855 | 1.734 / 51.5 | element 1 |
| 3 | 20.7238 | 0.05 | air |  |
| 4 | 4.1518 | 0.3 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.6752 | 1.27 | air | asphere |
| 6 | -35.7143 | 0.435 | 1.639 / 23.5 | element 3, asphere |
| 7 | 14.2188 | 0.233 | air | asphere |
| 8 | infinity | 0.267 | air |  |
| 9 | 16.0403 | 1.035 | 1.587 / 28.3 | element 4, asphere |
| 10 | -16.8467 | -0.668 | air | asphere |
| 11 | infinity | 1.056 | air |  |
| 12 | -1.8447 | 0.366 | 1.566 / 37.4 | element 5, asphere |
| 13 | -2.5625 | 0.102 | air | asphere |
| 14 | 3.6994 | 0.798 | 1.535 / 55.9 | element 6, asphere |
| 15 | 6.0091 | 4.792 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.906 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.478884 | -1.71443836E-02 | 2.67105784E-03 | -9.71888832E-04 | 6.43204378E-04 | -3.59944896E-04 | 1.39480284E-04 | -3.70876799E-05 |
| 5 | -0.059096 | -2.1633792E-02 | 1.65038642E-03 | 7.38521921E-05 | -3.34672974E-04 | 1.54879669E-04 | -4.49424051E-05 | 8.71946263E-06 |
| 6 | -74.8491 | -1.13990894E-02 | 3.75591183E-03 | -9.06182588E-04 | 1.13308403E-04 | -6.19218476E-05 | 4.76697578E-05 | -1.7962558E-05 |
| 7 | 36.4632 | -2.04269101E-02 | 5.40163333E-03 | 1.16967739E-03 | -2.55073191E-03 | 1.73623757E-03 | -7.27300757E-04 | 1.98888288E-04 |
| 9 | 44.5099 | -1.97417287E-02 | 3.15621099E-03 | -3.17146186E-05 | 2.35727217E-04 | -3.99770867E-04 | 1.93941921E-04 | -4.69731127E-05 |
| 10 | -57.4427 | -1.69945068E-02 | -6.54840785E-03 | 9.72052586E-03 | -6.51571374E-03 | 3.21973698E-03 | -1.27711741E-03 | 3.68600825E-04 |
| 12 | -1.09428 | 8.49768258E-02 | -9.46113555E-02 | 9.14601826E-02 | -6.04462813E-02 | 2.78992312E-02 | -9.26609728E-03 | 2.24430608E-03 |
| 13 | -1.07208 | 1.64596201E-02 | -1.36683606E-02 | 2.03318238E-02 | -1.31507256E-02 | 4.53396004E-03 | -7.5771249E-04 | -3.44495552E-06 |
| 14 | 0.0834837 | -8.579155E-02 | 4.14351936E-02 | -1.89431454E-02 | 6.43992761E-03 | -1.5850022E-03 | 2.88142824E-04 | -3.93553842E-05 |
| 15 | 1.20754 | -3.10631892E-02 | 3.76986704E-03 | 1.12643312E-03 | -1.21865145E-03 | 5.1712585E-04 | -1.35983071E-04 | 2.40834512E-05 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 4 | 6.77272208E-06 | -8.35720074E-07 | 6.65973099E-08 | -3.09310948E-09 | 6.35720838E-11 |
| 5 | -1.1475349E-06 | 9.74569603E-08 | -4.52050515E-09 | 6.64581432E-11 | 0 |
| 6 | 3.79388502E-06 | -4.57272444E-07 | 2.8641304E-08 | -6.89479119E-10 | 0 |
| 7 | -3.42960091E-05 | 3.38076941E-06 | -1.45375355E-07 | 0 | 0 |
| 9 | 5.82068639E-06 | -2.94666899E-07 | 0 | 0 | 0 |
| 10 | -7.08121268E-05 | 8.49223017E-06 | -5.75884169E-07 | 1.69020776E-08 | 0 |
| 12 | -3.9508302E-04 | 4.94513399E-05 | -4.18265954E-06 | 2.14266027E-07 | -5.00433142E-09 |
| 13 | 2.78364897E-05 | -5.76572423E-06 | 5.81900092E-07 | -3.05147984E-08 | 6.66051688E-10 |
| 14 | 4.03493842E-06 | -3.01775702E-07 | 1.54330384E-08 | -4.7724135E-10 | 6.66260772E-12 |
| 15 | -2.93072162E-06 | 2.42174072E-07 | -1.29932066E-08 | 4.08321927E-10 | -5.70432087E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.93 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.4 | mm | 0.0992 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.87 | mm | 0.127 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.16 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.26 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.07 | mm | 0.129 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
