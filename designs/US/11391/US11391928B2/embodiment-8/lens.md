# Telephoto lens, 6 elements, 28 mm, f/3.3

- lens: US11391928B2/embodiment-8
- source: US11391928B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3.3
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3.3, with a half field of 10.8 degrees.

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
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.562 | 1.626 | 1.545 / 56.1 | element 1, asphere |
| 2 | 31.985 | 1.195 | air | asphere |
| 3 | infinity | -0.5 | air | stop |
| 4 | 9.247 | 0.941 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.357 | 0.388 | air | asphere |
| 6 | 10.218 | 0.55 | 1.53 / 55.8 | element 3, asphere |
| 7 | 8.189 | 1.071 | air | asphere |
| 8 | 20.257 | 2.4 | 1.544 / 56 | element 4, asphere |
| 9 | -355.852 | 0.1 | air | asphere |
| 10 | 19.61 | 0.85 | 1.686 / 18.4 | element 5, asphere |
| 11 | 47.131 | 0.224 | air | asphere |
| 12 | 4.331 | 0.859 | 1.566 / 37.4 | element 6, asphere |
| 13 | 3.464 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 4.942 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.42241 | 3.5608E-04 | -1.8157E-05 | 3.1593E-06 | -1.6856E-07 | 4.8522E-09 | -3.4396E-11 | 0 |
| 2 | 45.135 | 6.9174E-04 | 6.6457E-05 | -1.6752E-06 | -2.7553E-07 | 2.2465E-08 | -4.7469E-10 | 0 |
| 4 | -1.3165 | -4.1663E-03 | 7.0412E-04 | -7.5149E-05 | 4.5862E-06 | -1.4463E-07 | 1.8553E-09 | 0 |
| 5 | -0.12129 | -7.1643E-03 | 1.4633E-03 | -2.0384E-04 | 1.5535E-05 | -5.9024E-07 | 8.6952E-09 | 0 |
| 6 | 1.1536 | -1.1131E-03 | 6.9067E-04 | -1.0895E-04 | 8.1005E-06 | -2.356E-07 | -1.3435E-09 | 1.2726E-10 |
| 7 | 0.28222 | -8.2411E-05 | -2.6651E-05 | 2.447E-06 | 4.0858E-09 | -1.3765E-08 | 2.7729E-10 | 0 |
| 8 | 16.37 | 6.3481E-04 | 3.243E-05 | -1.5517E-06 | -2.4473E-08 | 8.4743E-09 | -4.1511E-10 | 0 |
| 9 | -90 | 1.8573E-03 | 5.6731E-05 | -2.0636E-05 | 3.9413E-06 | -3.7238E-07 | 2.0005E-08 | -4.765E-10 |
| 10 | 18.937 | 2.5672E-03 | -5.107E-04 | 7.0937E-05 | -7.3238E-06 | 4.6255E-07 | -1.2803E-08 | 7.0931E-11 |
| 11 | -69.223 | 2.3375E-03 | -6.5584E-04 | 1.1903E-04 | -1.4905E-05 | 1.1392E-06 | -4.3523E-08 | 6.3307E-10 |
| 12 | -4.761 | -9.2746E-04 | -5.3788E-04 | 9.3847E-05 | -1.1745E-05 | 1.0147E-06 | -4.7015E-08 | 8.4764E-10 |
| 13 | -2.9969 | -2.3981E-03 | -1.3117E-05 | -3.3792E-06 | 1.3103E-06 | -7.8594E-08 | 5.2329E-10 | 3.9991E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.76 | mm | 0.142 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.79 | mm | 0.166 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -85.82 | mm | 0.687 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.33 | mm | 0.283 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 48.34 | mm | 0.387 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -47.7 | mm | 0.382 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.8 deg | 5.4 | mm | 0.108 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
