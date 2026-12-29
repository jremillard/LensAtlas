# Miniature camera lens, 5 elements, 3.55 mm, f/2.25

- lens: US10830998B2/embodiment-4
- source: US10830998B2
- example: Embodiment 4, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.25
- half_field_deg: 38.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.55 mm at f/2.25, with a half field of 38.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.972 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -10.236 | 0.094 | air | asphere |
| 4 | 48.309 | 0.356 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 3.261 | 0.503 | air | asphere |
| 6 | 4876.15 | 1.182 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.459 | 0.65 | air | asphere |
| 8 | -2.423 | 0.295 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 36.187 | 0.175 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.05 | 1.57683 / 31.5 | element 5 |
| 12 | 2.664 | 0.504 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.56361 | 2.3954E-03 | -5.251E-04 | -2.4023E-04 | -5.5257E-04 | -1.4995E-03 | -3.5637E-03 | -2.2939E-04 |
| 3 | 0 | 6.9309E-03 | 3.0342E-03 | 3.4766E-04 | -2.745E-03 | -4.7511E-03 | -4.864E-03 | -6.9761E-04 |
| 4 | 0 | 2.2531E-03 | 5.1392E-03 | 3.4065E-04 | 8.8919E-04 | 4.7536E-04 | 2.2024E-03 | -2.3264E-05 |
| 5 | 3.9322 | 5.739E-03 | -1.4558E-03 | 1.8646E-03 | 2.6521E-03 | 2.6167E-03 | 1.4918E-03 | 3.6344E-04 |
| 6 | 0 | -1.1438E-02 | -5.9687E-03 | 2.1925E-04 | 4.4166E-04 | 9.4471E-05 | 6.6584E-04 | 3.7933E-04 |
| 7 | -1.9727 | -1.0024E-02 | -6.6979E-04 | -5.8563E-03 | -6.3919E-03 | 8.8049E-04 | 3.929E-03 | 6.5589E-05 |
| 8 | 0.46004 | -1.3471E-02 | -7.0248E-03 | 7.5801E-03 | -1.5284E-03 | 2.1891E-03 | -2.2585E-05 | 2.4121E-04 |
| 9 | 0 | 1.1041E-03 | -4.3891E-03 | 1.0513E-04 | 8.5863E-06 | -3.5828E-05 | -2.4473E-05 | -1.7079E-06 |
| 12 | -20.063 | -3.2835E-03 | -5.748E-03 | -2.9746E-04 | -2.822E-05 | 2.0292E-06 | -9.4159E-06 | -5.4561E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -1.2138E-04 | -2.6549E-04 | -2.1294E-04 | -3.7734E-04 | -2.6465E-04 | -3.5325E-04 | -4.6309E-04 |
| 3 | -1.3785E-03 | -7.079E-04 | -5.0961E-04 | -4.7471E-04 | 6.0135E-05 | 2.6324E-05 | 3.0545E-05 |
| 4 | -2.7967E-05 | 3.0293E-04 | 3.9162E-05 | 2.9026E-04 | 1.2885E-04 | 1.1526E-04 | 1.0394E-04 |
| 5 | 2.5515E-04 | 3.9184E-04 | 2.3432E-04 | 3.5254E-04 | 8.3784E-05 | 1.8056E-05 | 1.3047E-04 |
| 6 | 3.5651E-04 | 1.6283E-04 | 1.1838E-04 | 9.5564E-05 | 5.1417E-06 | 1.8159E-05 | -2.1763E-06 |
| 7 | -2.7944E-05 | 1.8714E-05 | 1.8117E-05 | 1.9816E-05 | 2.8866E-06 | 2.1964E-06 | 2.1589E-06 |
| 8 | 3.4786E-05 | 3.1051E-05 | -5.2244E-08 | -1.3886E-06 | 3.5207E-06 | -4.0039E-06 | -9.6765E-07 |
| 9 | -1.0215E-06 | -3.3877E-07 | -4.306E-08 | 2.0213E-08 | -3.4473E-08 | -6.7617E-09 | 7.9905E-09 |
| 12 | -1.9525E-09 | 3.8602E-08 | 3.2395E-09 | -3.8448E-09 | -1.7079E-09 | 1.0333E-10 | -1.1394E-10 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | -4.9266E-05 | -2.1493E-05 | -8.9615E-05 | -7.3907E-05 |
| 5 | 4.0473E-05 | -6.1049E-05 | -1.1803E-05 | -8.7969E-05 |
| 6 | -6.0243E-06 | 5.9617E-06 | 2.3446E-06 | -3.1935E-06 |
| 7 | 4.1671E-07 | 1.6163E-07 | -1.6039E-07 | -4.8219E-07 |
| 8 | -2.4417E-07 | -5.8112E-07 | -1.6699E-07 | -1.7213E-07 |
| 9 | -2.3607E-09 | -3.6936E-10 | -3.3441E-10 | -5.8511E-11 |
| 12 | -1.5242E-11 | -1.8945E-11 | 3.8149E-12 | -1.3666E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.75 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
