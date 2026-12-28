# Miniature camera lens, 5 elements, 4.95 mm, f/2.3

- lens: US10678020B2/example-1
- source: US10678020B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 4.95 mm at f/2.3, with a half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7802 | 0.9461 | 1.544 / 55.86 | element 1, asphere |
| 2 | -4.4378 | 0.04 | air | asphere |
| 3 | 132.2669 | 0.207 | 1.661 / 20.37 | element 2, asphere |
| 4 | 3.6 | 0.217 | air | asphere |
| 5 | infinity | 0.3037 | 1.535 / 55.66 | stop, asphere |
| 6 | infinity | 0.8258 | air | asphere |
| 7 | -3.0491 | 0.2 | 1.544 / 55.86 | element 3, asphere |
| 8 | -25.4216 | 0.3156 | air | asphere |
| 9 | 18.6788 | 0.4452 | 1.661 / 20.37 | element 4, asphere |
| 10 | -10.7156 | 0.0861 | air | asphere |
| 11 | -5.4059 | 0.3444 | 1.535 / 55.66 | element 5, asphere |
| 12 | 10.4162 | 0.0101 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.7883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.660269 | 2.469511E-02 | -2.04879E-03 | -5.223881E-03 | 6.233252E-03 | -3.1547E-03 | 6.571396E-04 | 2.701078E-05 |
| 2 | -11.91489 | 4.071218E-02 | 2.749852E-02 | -5.184218E-02 | 2.015429E-02 | 1.451411E-02 | -1.343663E-02 | 3.178197E-03 |
| 3 | 0 | 4.83322E-02 | 9.043305E-02 | -3.324224E-02 | -1.853423E-01 | 2.348367E-01 | -9.39311E-02 | 1.003331E-02 |
| 4 | -3.259898 | 7.758519E-02 | 1.14977E-01 | 8.029382E-02 | -2.760855E-01 | -8.066624E-02 | 3.979531E-01 | -1.645744E-01 |
| 5 | 0 | 1.213871E-01 | 7.901393E-02 | -6.251477E-04 | -1.546872E-01 | 6.81954E-02 | 0 | 0 |
| 6 | 0 | 7.591957E-03 | 3.698995E-02 | -9.985825E-02 | 2.330313E-02 | -3.67421E-02 | 0 | 0 |
| 7 | 8.641597 | -2.237762E-01 | 5.053168E-01 | -2.231782E-01 | -3.813308E-01 | 1.329591E-01 | 0 | 0 |
| 8 | 98.99756 | -2.77863E-01 | 5.307494E-01 | 9.895047E-02 | -6.893191E-01 | 3.538492E-01 | 0 | 0 |
| 9 | 0 | -1.589417E-01 | -3.055324E-01 | 7.985743E-01 | -9.772045E-01 | 6.158385E-01 | -1.462924E-01 | 0 |
| 10 | 71.14994 | -7.262471E-02 | -2.569834E-01 | 4.225867E-01 | -3.151506E-01 | 1.230874E-01 | -1.780764E-02 | 0 |
| 11 | 8.042867 | -2.368421E-01 | 3.005668E-01 | -1.447787E-01 | 4.210511E-02 | -8.184242E-03 | 0 | 0 |
| 12 | 45.66465 | -2.547951E-01 | 3.010466E-01 | -2.104653E-01 | 7.707323E-02 | -1.245526E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.94 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 18.0 deg | 1.66 | mm | 0.0332 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
