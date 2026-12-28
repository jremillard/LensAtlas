# Wide-angle lens, 6 elements, 3.164 mm, f/2.75

- lens: US11215794B2/embodiment-1
- source: US11215794B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.164
- f_number: 2.75
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.164 mm at f/2.75, with a half field of 45.4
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
- Half field: 45.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.232 | 0.24 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 1.343 | 0.105 | air | 2 in the patent, asphere |
| 4 | 7.94 | 0.42 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -1.607 | 0.033 | air | 4 in the patent, asphere |
| 6 | -25.59 | 0.293 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -24.164 | 0.318 | air | 6 in the patent, asphere |
| 8 | -0.958 | 0.967 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.664 | 0.034 | air | 8 in the patent, asphere |
| 10 | -1.4 | 0.242 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -2.643 | 0.043 | air | 10 in the patent, asphere |
| 12 | 0.99 | 0.841 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.411 | 0.989 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.3578 | -1.0462E-02 | 2.0931E+00 | -1.1499E+01 | -3.2238E+01 | 4.3321E+02 | -1.343E+03 | 1.3781E+03 |
| 3 | 2.8415 | 5.6462E-02 | -1.8929E+00 | 8.725E+00 | -2.0199E+01 | -1.6857E+01 | 1.3812E+02 | -2.0103E+02 |
| 4 | 38.64 | 1.6411E-01 | -5.6774E-01 | 3.4487E+00 | 2.861E+00 | -3.2309E+00 | -3.7318E+01 | 4.2298E+01 |
| 5 | 2.0434 | -2.5885E-01 | 1.4347E-01 | 3.2363E+00 | -6.9023E+00 | -1.2424E+01 | 7.7694E+01 | -7.2511E+01 |
| 6 | 0 | -3.1971E-01 | -4.4881E-02 | 5.4751E-01 | -1.2091E+00 | -3.8174E+00 | 1.898E+01 | -3.2301E+01 |
| 7 | 0 | -3.8948E-02 | -4.4311E-01 | 1.8304E-01 | 4.5968E-01 | -2.2513E-01 | -1.6649E+00 | 1.9365E+00 |
| 8 | -2.3116 | -1.4482E-01 | -1.0651E-01 | -1.3501E-01 | 1.0438E-01 | 8.2364E-01 | 1.0225E+00 | -1.5792E+00 |
| 9 | 0.78595 | -1.246E-01 | 6.0787E-02 | 8.0789E-03 | 3.2044E-04 | -1.4691E-03 | 2.9865E-03 | 6.3391E-03 |
| 10 | -14.534 | -7.5082E-02 | -2.7654E-02 | 1.1757E-02 | -1.9632E-03 | -4.4921E-03 | -1.1367E-03 | 1.3099E-03 |
| 11 | -2.8371 | 3.4322E-02 | -1.3138E-02 | -2.4129E-03 | 1.4646E-04 | 2.6866E-04 | 3.3631E-05 | -1.9419E-05 |
| 12 | -6.0576 | -4.4214E-02 | 7.9291E-03 | -2.2089E-04 | -5.7001E-05 | -2.9139E-06 | 6.5104E-07 | 8.7456E-09 |
| 13 | -3.6778 | -3.5756E-02 | 3.3763E-03 | -1.8137E-04 | 3.2771E-05 | -2.3926E-06 | -2.159E-07 | 1.305E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.164 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.395 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
