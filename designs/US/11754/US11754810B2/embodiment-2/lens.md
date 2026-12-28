# Miniature camera lens, 7 elements, 6.146 mm, f/1.8

- lens: US11754810B2/embodiment-2
- source: US11754810B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.146
- f_number: 1.8
- half_field_deg: 41.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 6.146 mm at f/1.8, with a half field
of 41.85 degrees.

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
- Half field: 41.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.777 | air | stop in the patent, stop |
| 2 | 2.204 | 0.982 | 1.497 / 81.6 | 1 in the patent, element 1, asphere |
| 3 | 6.142 | 0.251 | air | 2 in the patent, asphere |
| 4 | 9.096 | 0.32 | 1.68 / 18.14 | 3 in the patent, element 2, asphere |
| 5 | 6.32 | 0.248 | air | 4 in the patent, asphere |
| 6 | 10.72 | 0.35 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 48.335 | 0.34 | air | 6 in the patent, asphere |
| 8 | 611254711 | 0.375 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 16.015 | 0.504 | air | 8 in the patent, asphere |
| 10 | -17.185 | 0.59 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | -12.649 | 0.296 | air | 10 in the patent, asphere |
| 12 | 2.823 | 0.58 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 8.04 | 0.77 | air | 12 in the patent, asphere |
| 14 | -4.154 | 0.5 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 5.367 | 0.188 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.582 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.21615 | 3.0152E-03 | 1.1606E-04 | 9.231E-04 | -5.9943E-04 | 1.5309E-04 | 9.9193E-05 | -9.7079E-05 |
| 3 | -26.271 | 9.9428E-03 | -2.9256E-03 | -2.6115E-04 | 9.1517E-04 | -5.9601E-04 | 5.537E-05 | 8.7215E-05 |
| 4 | 27.633 | -2.0637E-02 | 5.5133E-03 | -1.1443E-03 | 6.785E-04 | 1.5748E-04 | -3.7481E-04 | 2.2583E-04 |
| 5 | -34.889 | 2.7427E-03 | 4.3244E-04 | 1.8931E-03 | -1.8957E-03 | 5.5642E-03 | -6.8426E-03 | 4.5734E-03 |
| 6 | -99.9 | -7.3403E-03 | -6.0271E-03 | -5.8266E-03 | 6.1727E-03 | -5.0991E-03 | 2.6173E-03 | -8.6721E-04 |
| 7 | -99.99 | -1.8461E-02 | -8.975E-03 | 2.3132E-02 | -5.3287E-02 | 6.4341E-02 | -4.699E-02 | 2.0487E-02 |
| 8 | 99.76 | -5.6335E-02 | 1.1453E-02 | -3.0017E-02 | 5.1953E-02 | -5.9123E-02 | 4.1875E-02 | -1.8078E-02 |
| 9 | -88.715 | -4.1043E-02 | 3.6217E-03 | -1.1353E-03 | -9.5565E-04 | 1.6116E-03 | -1.0873E-03 | 4.1514E-04 |
| 10 | -99.99 | -2.0138E-02 | 2.2223E-03 | -1.0577E-03 | -2.2226E-03 | 2.065E-03 | -1.0347E-03 | 3.1933E-04 |
| 11 | -74.654 | -7.9998E-02 | 3.4089E-02 | -1.5548E-02 | 6.3061E-03 | -2.221E-03 | 5.6413E-04 | -8.58E-05 |
| 12 | -9.9204 | 5.1133E-04 | -1.5413E-02 | 4.2537E-03 | -9.784E-04 | 1.8441E-04 | -2.1404E-05 | 1.3822E-06 |
| 13 | 2.7834 | 3.2962E-02 | -2.7045E-02 | 7.6668E-03 | -1.3889E-03 | 1.7064E-04 | -1.3631E-05 | 6.4951E-07 |
| 14 | -0.52133 | -3.352E-02 | 1.2774E-02 | -2.0735E-03 | 2.2523E-04 | -1.823E-05 | 1.0745E-06 | -4.2197E-08 |
| 15 | -37.127 | -2.5755E-02 | 5.4879E-03 | -9.1256E-04 | 1.1699E-04 | -1.0756E-05 | 6.5792E-07 | -2.506E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.1398E-05 | -4.0047E-06 |
| 3 | -3.6659E-05 | 4.2333E-06 |
| 4 | -5.2615E-05 | 3.5529E-06 |
| 5 | -1.5713E-03 | 2.2968E-04 |
| 6 | 2.2302E-04 | -2.7757E-05 |
| 7 | -4.8457E-03 | 4.7671E-04 |
| 8 | 4.393E-03 | -4.6278E-04 |
| 9 | -8.4323E-05 | 7.0608E-06 |
| 10 | -5.4616E-05 | 3.8861E-06 |
| 11 | 6.8396E-06 | -2.2008E-07 |
| 12 | -4.5104E-08 | 5.6222E-10 |
| 13 | -1.5899E-08 | 1.3868E-10 |
| 14 | 9.6564E-10 | -9.6427E-12 |
| 15 | 5.3578E-10 | -4.904E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.146 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.855 deg | 5.644 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
