# Miniature camera lens, 8 elements, 6.714 mm, f/2.48

- lens: US11966023B2/embodiment-3
- source: US11966023B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.714
- f_number: 2.48
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.714 mm at f/2.48, with a half field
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
| 1 | infinity | -0.568 | air | stop in the patent, stop |
| 2 | 1.781 | 1.15 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -5.073 | 0.025 | air | 2 in the patent, asphere |
| 4 | -7.154 | 0.21 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -5.258 | 0.045 | air | 4 in the patent, asphere |
| 6 | -14.352 | 0.244 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 1.419 | 0.07 | air | 6 in the patent, asphere |
| 8 | 2.282 | 0.339 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 3.688 | 0.37 | air | 8 in the patent, asphere |
| 10 | -200.912 | 0.339 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | 66.733 | 0.101 | air | 10 in the patent, asphere |
| 12 | -12.962 | 0.311 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -107.306 | 0.487 | air | 12 in the patent, asphere |
| 14 | -17.006 | 0.737 | 1.67 / 19.39 | 13 in the patent, element 7, asphere |
| 15 | -9.665 | 0.356 | air | 14 in the patent, asphere |
| 16 | -13.391 | 0.788 | 1.5439 / 55.95 | 15 in the patent, element 8, asphere |
| 17 | 44.53 | 0.081 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.85 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14316 | -2.6005E-03 | -9.7205E-04 | -2.8294E-04 | 2.6164E-04 | -1.2889E-03 | 1.6935E-03 | -1.2717E-03 |
| 3 | -65.936 | 6.7939E-02 | -1.8126E-01 | 4.5489E-01 | -7.4774E-01 | 8.1063E-01 | -5.7866E-01 | 2.6236E-01 |
| 4 | 0.20413 | 1.0354E-01 | -2.1476E-01 | 5.3567E-01 | -8.6991E-01 | 9.3123E-01 | -6.517E-01 | 2.8888E-01 |
| 5 | 4.5221 | 2.3741E-01 | -4.5523E-01 | 9.7575E-01 | -1.7695E+00 | 2.5029E+00 | -2.5508E+00 | 1.7313E+00 |
| 6 | 69.984 | 1.0954E-01 | -2.2301E-01 | 2.8246E-01 | -2.6903E-01 | 3.4481E-01 | -5.1729E-01 | 5.2104E-01 |
| 7 | -5.736 | -7.9901E-03 | 2.9878E-01 | -1.1464E+00 | 2.0964E+00 | -2.2495E+00 | 1.2794E+00 | -1.9522E-01 |
| 8 | -21.685 | 2.1687E-01 | -2.4821E-01 | 5.2968E-01 | -1.8715E+00 | 4.2235E+00 | -5.7973E+00 | 4.627E+00 |
| 9 | -73.852 | 2.4407E-01 | -4.0971E-01 | 1.2807E+00 | -3.2683E+00 | 6.2793E+00 | -8.3446E+00 | 7.0502E+00 |
| 10 | 99 | -1.52E-01 | 2.1573E-02 | -1.9056E-01 | 5.8678E-01 | -1.1025E+00 | 1.4442E+00 | -1.1495E+00 |
| 11 | -99 | -1.5485E-01 | 1.1452E-01 | -2.438E-01 | 3.4782E-01 | -3.9677E-01 | 4.6519E-01 | -4.0405E-01 |
| 12 | 88.521 | 8.0983E-03 | 1.5825E-01 | -1.4283E-01 | -1.0686E-01 | 3.7188E-01 | -3.89E-01 | 2.144E-01 |
| 13 | 99 | 1.0881E-02 | 8.6817E-02 | -3.3583E-02 | -4.8646E-02 | 4.7905E-02 | -8.0591E-03 | -7.9788E-03 |
| 14 | 49.708 | -5.06E-02 | 2.3821E-04 | 1.9682E-02 | -2.4806E-02 | 1.7503E-02 | -8.5299E-03 | 2.7053E-03 |
| 15 | 15.014 | -2.9443E-02 | -9.3218E-03 | 2.3821E-02 | -2.0498E-02 | 1.0096E-02 | -3.2069E-03 | 6.5845E-04 |
| 16 | 13.176 | -3.6357E-02 | -1.4712E-03 | 1.9631E-02 | -1.3836E-02 | 4.8058E-03 | -9.1982E-04 | 9.4247E-05 |
| 17 | -22.684 | -3.8972E-02 | 5.5709E-03 | 1.2454E-03 | -8.9854E-04 | 1.492E-04 | 9.0789E-06 | -6.3524E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.8476E-04 | -8.0272E-05 |
| 3 | -6.8756E-02 | 7.9613E-03 |
| 4 | -7.4545E-02 | 8.68E-03 |
| 5 | -6.9489E-01 | 1.2393E-01 |
| 6 | -2.8167E-01 | 6.2547E-02 |
| 7 | -9.6278E-02 | 1.83E-02 |
| 8 | -1.9125E+00 | 2.9256E-01 |
| 9 | -3.3728E+00 | 6.9221E-01 |
| 10 | 4.8243E-01 | -6.6249E-02 |
| 11 | 1.9725E-01 | -4.0035E-02 |
| 12 | -6.2891E-02 | 7.8001E-03 |
| 13 | 4.2914E-03 | -6.444E-04 |
| 14 | -4.7025E-04 | 3.3206E-05 |
| 15 | -7.8125E-05 | 3.9807E-06 |
| 16 | -4.3023E-06 | 3.2754E-08 |
| 17 | 8.4262E-07 | -3.9676E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.714 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
