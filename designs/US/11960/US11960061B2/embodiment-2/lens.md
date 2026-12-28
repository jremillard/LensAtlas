# Miniature camera lens, 6 elements, 9.509 mm, f/2.45

- lens: US11960061B2/embodiment-2
- source: US11960061B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.509
- f_number: 2.45
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 9.509 mm at f/2.45, with a half field
of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.658 | air | stop in the patent, stop |
| 2 | 2.973 | 1.177 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -15.189 | 0.812 | air | 2 in the patent, asphere |
| 4 | -6.288 | 0.372 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 12.891 | 0.7 | air | 4 in the patent, asphere |
| 6 | 4.529 | 0.23 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 4.235 | 1.909 | air | 6 in the patent, asphere |
| 8 | -7.553 | 0.301 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -4.859 | 0.03 | air | 8 in the patent, asphere |
| 10 | -82.392 | 1.01 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | -36.252 | 0.605 | air | 10 in the patent, asphere |
| 12 | -5.704 | 1.318 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 29.813 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.343 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24293 | 3.6724E-04 | -2.5928E-05 | -8.9795E-05 | 1.3988E-04 | -1.2701E-04 | 6.2264E-05 | -1.7517E-05 |
| 3 | -83.064 | 5.1483E-04 | 1.663E-04 | 1.6696E-04 | -3.293E-04 | 2.3055E-04 | -9.1352E-05 | 2.0976E-05 |
| 4 | -77.557 | -1.8599E-02 | 3.9055E-02 | -3.5669E-02 | 2.5778E-02 | -1.3845E-02 | 5.1751E-03 | -1.256E-03 |
| 5 | 13.929 | 7.3577E-03 | 1.2746E-02 | -3.4533E-03 | -1.5564E-03 | 3.4508E-03 | -2.444E-03 | 9.3988E-04 |
| 6 | 4.3372 | -4.6314E-02 | 2.0506E-02 | -4.8873E-03 | 5.2074E-03 | -5.1167E-03 | 2.7645E-03 | -8.5328E-04 |
| 7 | 3.6676 | -3.1835E-02 | 1.4424E-02 | -3.7835E-03 | 4.7439E-03 | -4.6968E-03 | 2.4837E-03 | -7.3528E-04 |
| 8 | 9.871 | -2.9956E-03 | -1.0989E-03 | -3.7239E-03 | -2.3433E-03 | 3.0589E-03 | -1.3103E-03 | 2.7569E-04 |
| 9 | 1.3207 | 2.878E-02 | -2.8224E-02 | 1.1853E-02 | -6.2923E-03 | 3.0494E-03 | -9.898E-04 | 1.8879E-04 |
| 10 | -99 | 2.231E-02 | -2.9258E-02 | 1.7037E-02 | -5.5498E-03 | 1.1028E-03 | -1.3457E-04 | 9.4266E-06 |
| 11 | 0.30632 | -8.0818E-03 | -5.0088E-03 | 3.3092E-03 | -7.4247E-04 | 4.9148E-05 | 8.6864E-06 | -2.007E-06 |
| 12 | -1.1087 | -3.4429E-03 | -7.8293E-03 | 4.4898E-03 | -9.5267E-04 | 6.0379E-05 | 9.8005E-06 | -2.1124E-06 |
| 13 | -74.621 | -5.3371E-03 | -3.7593E-03 | 1.9676E-03 | -4.9997E-04 | 7.7854E-05 | -7.9938E-06 | 5.3286E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.6482E-06 | -1.6973E-07 |
| 3 | -2.5991E-06 | 1.3079E-07 |
| 4 | 1.7668E-04 | -1.088E-05 |
| 5 | -1.9465E-04 | 1.708E-05 |
| 6 | 1.4241E-04 | -1.0001E-05 |
| 7 | 1.1489E-04 | -7.2224E-06 |
| 8 | -2.8502E-05 | 1.2143E-06 |
| 9 | -1.8915E-05 | 7.7939E-07 |
| 10 | -3.0889E-07 | 1.7953E-09 |
| 11 | 1.5566E-07 | -4.4667E-09 |
| 12 | 1.509E-07 | -3.9508E-09 |
| 13 | -2.0843E-08 | 3.6071E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.509 | mm | 0.038 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.0 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
