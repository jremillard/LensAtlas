# Camera lens, 4 elements, 14.24 mm, f/2.54

- lens: US12730281B2/embodiment-9
- source: US12730281B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.24
- f_number: 2.54
- half_field_deg: 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 14.24 mm at f/2.54, with a half field of 16.5 degrees.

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
- Half field: 16.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.624 | air | stop |
| 2 | 5.3405 | 1.3 | 1.806 / 40.7 | element 1, asphere |
| 3 | -10.6328 | 0.153 | air | asphere |
| 4 | -11.4452 | 0.3 | 1.587 / 28.3 | element 2, asphere |
| 5 | 13.1604 | 0.194 | air | asphere |
| 6 | 7.1898 | 0.35 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.9053 | 0.734 | air | asphere |
| 8 | -7.2361 | 0.469 | 1.544 / 56 | element 4, asphere |
| 9 | -9.4189 | 0.136 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 14 | 1.603 / 60.6 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.66042 | 8.7086079E-04 | -1.8321636E-04 | 6.9753282E-05 | -3.8309868E-05 | 9.2730745E-06 | -1.0021832E-06 | 4.1733117E-08 |
| 3 | 2.57207 | 8.0862753E-03 | -2.9578154E-03 | 9.4239256E-04 | -1.7195407E-04 | 1.8461528E-05 | -1.1732748E-06 | 3.785545E-08 |
| 4 | -47.1008 | 2.2530007E-02 | -1.909103E-02 | 1.1370441E-02 | -4.1681412E-03 | 9.9805382E-04 | -1.5750018E-04 | 1.5581848E-05 |
| 5 | 10.7015 | 2.8232284E-02 | -4.5137745E-02 | 3.6789468E-02 | -1.6799848E-02 | 4.4685469E-03 | -6.6650181E-04 | 4.1854842E-05 |
| 6 | 1.36395 | 1.2137066E-02 | -4.8058838E-02 | 5.156987E-02 | -2.9194248E-02 | 9.7777436E-03 | -2.0003182E-03 | 2.463296E-04 |
| 7 | -0.607218 | 2.8914525E-03 | -2.8884924E-02 | 3.8045036E-02 | -2.483045E-02 | 9.5230906E-03 | -2.2396536E-03 | 3.2273478E-04 |
| 8 | -94.1011 | -1.5467342E-02 | 1.5431577E-02 | -6.2464618E-03 | 2.158533E-03 | -7.0702776E-04 | 1.9086149E-04 | -3.3602465E-05 |
| 9 | -99 | -5.3045537E-04 | 3.3113549E-03 | 2.4527484E-03 | -3.3523462E-03 | 1.9312391E-03 | -6.5702272E-04 | 1.3449171E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | -8.610357E-07 | 1.9871841E-08 | 0 |
| 5 | 1.9527553E-06 | -4.5091634E-07 | 1.9476471E-08 |
| 6 | -1.6806174E-05 | 4.8778896E-07 | 0 |
| 7 | -2.6515943E-05 | 9.6012891E-07 | 0 |
| 8 | 3.2502883E-06 | -1.3215777E-07 | 0 |
| 9 | -1.5326566E-05 | 7.4562842E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.24 | mm | 0.057 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.38 | mm | 0.083 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.35 | mm | 0.107 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -62.09 | mm | 0.497 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
