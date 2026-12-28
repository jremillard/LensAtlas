# Miniature camera lens, 5 elements, 3.48 mm, f/2.36

- lens: US8810921B1/embodiment-5
- source: US8810921B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.36
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.48 mm at f/2.36, with a half field
of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.822 | 0.343 | 1.514 / 56.8 | element 1, asphere |
| 3 | 1.818 | 0.072 | air | asphere |
| 4 | 1.873 | 0.401 | 1.486 / 85.2 | element 2, asphere |
| 5 | -102.237 | 0.421 | air | asphere |
| 6 | -3.29 | 0.323 | 1.633 / 23.4 | element 3, asphere |
| 7 | 80.098 | 0.196 | air | asphere |
| 8 | -10.992 | 0.846 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.129 | 0.397 | air | asphere |
| 10 | 1.732 | 0.35 | 1.514 / 56.8 | element 5, asphere |
| 11 | 0.745 | 0.8 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.0622 | 9.6757E-02 | 2.891E-02 | -6.0389E-01 | 1.5325E+00 | -2.1041E+00 | 1.5344E+00 | -5.5299E-01 |
| 3 | -7.8551 | -6.038E-02 | -1.9424E-01 | 3.1024E-01 | -9.1973E-01 | 8.9022E-01 | -2.99E-01 | -1.0451E-01 |
| 4 | -4.7156 | -1.2439E-01 | -1.3884E-01 | 1.1242E-01 | -8.1382E-01 | 7.5425E-01 | -3.4386E-01 | 2.142E-01 |
| 5 | 50 | -1.1557E-01 | -1.3933E-01 | 9.8773E-02 | -4.4307E-01 | 5.6433E-01 | -2.1527E-01 | 6.2571E-02 |
| 6 | 4.4119 | -2.4338E-01 | -1.6453E-01 | 3.581E-01 | -6.1334E-01 | 1.131E+00 | -8.2482E-01 | 2.0267E-01 |
| 7 | -1 | -2.1353E-01 | 2.0616E-01 | -5.2517E-01 | 7.3211E-01 | -4.4861E-01 | 1.1022E-01 | -4.3787E-04 |
| 8 | 32.644 | -7.0398E-02 | 3.8301E-01 | -9.1927E-01 | 1.0403E+00 | -6.3041E-01 | 1.9105E-01 | -2.1302E-02 |
| 9 | -2.3159 | -4.8988E-02 | 9.6577E-02 | -7.5536E-02 | 1.0777E-02 | 1.6809E-02 | -8.8465E-03 | 1.3604E-03 |
| 10 | -20 | -1.3904E-01 | 4.9289E-02 | -1.595E-02 | 4.834E-03 | -8.7335E-04 | 6.4566E-05 | -5.7839E-07 |
| 11 | -3.6647 | -1.1781E-01 | 5.3874E-02 | -1.8541E-02 | 4.1562E-03 | -5.8134E-04 | 4.5959E-05 | -1.5589E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 57.06 | mm | 0.456 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
