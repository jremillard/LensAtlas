# Miniature camera lens, 8 elements, 6.746 mm, f/2.48

- lens: US11966023B2/embodiment-2
- source: US11966023B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.746
- f_number: 2.48
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.746 mm at f/2.48, with a half field
of 23.2 degrees.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.714 | air | stop in the patent, stop |
| 2 | 1.597 | 0.994 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -5.335 | 0.029 | air | 2 in the patent, asphere |
| 4 | -10.645 | 0.21 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -6.206 | 0.066 | air | 4 in the patent, asphere |
| 6 | -12.192 | 0.2 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 1.58 | 0.091 | air | 6 in the patent, asphere |
| 8 | 14.43 | 0.203 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 56.717 | 0.35 | air | 8 in the patent, asphere |
| 10 | -1283.093 | 0.2 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | 6.363 | 0.035 | air | 10 in the patent, asphere |
| 12 | -45.464 | 0.248 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -10.497 | 1.761 | air | 12 in the patent, asphere |
| 14 | -5.216 | 0.405 | 1.67 / 19.39 | 13 in the patent, element 7, asphere |
| 15 | -4.354 | 0.108 | air | 14 in the patent, asphere |
| 16 | -2.262 | 0.523 | 1.5439 / 55.95 | 15 in the patent, element 8, asphere |
| 17 | -3.44 | 0.081 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.413 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1027 | -2.3645E-03 | -3.4516E-03 | 1.0192E-02 | -2.3583E-02 | 2.9673E-02 | -2.2212E-02 | 8.6516E-03 |
| 3 | -98.994 | 7.5061E-02 | -1.5042E-01 | 3.5261E-01 | -5.1906E-01 | 4.7722E-01 | -2.7906E-01 | 9.9908E-02 |
| 4 | -4.5432 | 9.46E-02 | -2.1257E-01 | 4.8734E-01 | -6.2052E-01 | 4.6615E-01 | -1.7692E-01 | 5.123E-03 |
| 5 | 1.0354 | 2.686E-01 | -4.9812E-01 | 6.0841E-01 | -1.4538E-01 | -6.2418E-01 | 9.9676E-01 | -7.3462E-01 |
| 6 | -99 | 2.0872E-01 | -3.0649E-01 | -6.5995E-01 | 3.5457E+00 | -7.0215E+00 | 7.9507E+00 | -5.3787E+00 |
| 7 | -9.367 | -2.7441E-02 | 4.5248E-01 | -2.0639E+00 | 3.4761E+00 | -1.996E+00 | -2.1128E+00 | 4.4672E+00 |
| 8 | 14.849 | 3.5857E-02 | 6.142E-01 | -1.2499E+00 | -1.0045E+00 | 9.3218E+00 | -1.9919E+01 | 2.174E+01 |
| 9 | 88.7 | 2.4203E-01 | 1.5792E-01 | -6.7962E-03 | -2.6322E+00 | 1.2652E+01 | -2.9011E+01 | 3.68E+01 |
| 10 | -99 | -9.8288E-02 | -2.1699E-01 | -4.2396E-01 | 2.5503E+00 | -7.7239E+00 | 1.7194E+01 | -2.4142E+01 |
| 11 | -97.18 | -9.4249E-02 | -8.2143E-02 | 2.0216E-05 | -4.7269E-01 | 2.4123E+00 | -4.5494E+00 | 4.4953E+00 |
| 12 | -96.414 | -2.1254E-02 | 2.4923E-01 | -6.5792E-02 | -4.2101E-01 | 5.8701E-01 | -3.0151E-01 | 3.3414E-02 |
| 13 | -99 | -1.6558E-03 | 1.3985E-01 | -1.0011E-01 | 3.8894E-01 | -1.0788E+00 | 1.3392E+00 | -8.5266E-01 |
| 14 | 1.4512 | -4.2943E-02 | 4.5203E-02 | -7.925E-02 | 7.3216E-02 | -3.9514E-02 | 1.3382E-02 | -2.7809E-03 |
| 15 | 1.5808 | -2.7919E-02 | 1.7408E-03 | -1.8976E-02 | 2.7495E-02 | -1.7974E-02 | 6.5885E-03 | -1.3721E-03 |
| 16 | -4.1997 | 1.5097E-03 | -1.0197E-01 | 1.4616E-01 | -9.9739E-02 | 3.9356E-02 | -9.4534E-03 | 1.3647E-03 |
| 17 | -9.94 | -1.9539E-02 | -4.9121E-02 | 7.1913E-02 | -4.6599E-02 | 1.7598E-02 | -4.1664E-03 | 6.1371E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.2592E-03 | -1.2503E-04 |
| 3 | -1.993E-02 | 1.693E-03 |
| 4 | 2.1308E-02 | -5.9834E-03 |
| 5 | 2.9743E-01 | -5.6343E-02 |
| 6 | 2.0316E+00 | -3.2976E-01 |
| 7 | -3.0303E+00 | 7.7025E-01 |
| 8 | -1.2579E+01 | 3.0678E+00 |
| 9 | -2.5037E+01 | 7.1383E+00 |
| 10 | 1.8721E+01 | -6.1329E+00 |
| 11 | -2.3254E+00 | 4.8477E-01 |
| 12 | 1.9148E-02 | -4.1335E-03 |
| 13 | 2.7411E-01 | -3.5226E-02 |
| 14 | 3.2186E-04 | -1.5832E-05 |
| 15 | 1.5124E-04 | -6.8602E-06 |
| 16 | -1.0876E-04 | 3.6746E-06 |
| 17 | -5.1736E-05 | 1.914E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.746 | mm | 0.027 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
