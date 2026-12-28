# Miniature camera lens, 4 elements, 9.9 mm, f/2.6

- lens: US11262530B2/example-4
- source: US11262530B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.9
- f_number: 2.6
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens composed
of five optical elements". It has 4 elements and 10 aspheric surfaces. The focal length is 9.9 mm at
f/2.6, with a half field of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 2.5308 | 1.134 | 1.544 / 55.86 | element 1, asphere |
| 3 | -2069.028 | 0.0975 | air | asphere |
| 4 | infinity | 0.0047 | air | stop |
| 5 | 17.3664 | 0.439 | 1.661 / 20.37 | element 2, asphere |
| 6 | 4.5432 | 1.3411 | air | asphere |
| 7 | 4.6866 | 0.3 | 1.535 / 55.66 | element 3, asphere |
| 8 | 2.503 | 0.9396 | air | asphere |
| 9 | infinity | 0.4282 | 1.661 / 20.37 | asphere |
| 10 | infinity | 0.1304 | air | asphere |
| 11 | 2.9368 | 0.3263 | 1.535 / 55.66 | element 4, asphere |
| 12 | 3.2383 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 3.3217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.107324E-04 | 2.805118E-05 | -4.668923E-04 | 8.151119E-05 | 0 | 0 | 0 |
| 3 | 0 | -7.557835E-03 | 3.586297E-03 | -2.452053E-04 | -2.706636E-05 | -3.373375E-06 | 6.170776E-08 | 0 |
| 5 | 0 | -1.848474E-02 | 1.681657E-02 | -4.109219E-03 | 4.807371E-04 | -5.734298E-05 | 0 | 0 |
| 6 | -6.08 | -5.114836E-03 | 2.319237E-02 | -9.474571E-03 | 3.843876E-03 | -1.406831E-03 | 2.416671E-04 | -1.70504E-05 |
| 7 | 0 | -1.254475E-01 | 1.006195E-01 | -1.503095E-02 | -2.213184E-02 | 1.726926E-02 | -5.044697E-03 | 4.88743E-04 |
| 8 | 0 | -1.630424E-01 | 1.333784E-01 | -4.349255E-02 | -2.453462E-03 | 8.650524E-03 | -2.11324E-03 | 0 |
| 9 | 0 | -6.627008E-02 | 1.572419E-03 | 5.137366E-02 | -7.350033E-02 | 4.442658E-02 | -1.348266E-02 | 1.716118E-03 |
| 10 | 0 | -2.146244E-01 | 2.515114E-01 | -1.804595E-01 | 7.041214E-02 | -1.508759E-02 | 1.554788E-03 | -3.255704E-05 |
| 11 | 0 | -3.996676E-01 | 3.707728E-01 | -2.364812E-01 | 8.748925E-02 | -1.784329E-02 | 1.892217E-03 | -8.35774E-05 |
| 12 | -9 | -1.758609E-01 | 1.183279E-01 | -6.281345E-02 | 2.075816E-02 | -3.906984E-03 | 3.668059E-04 | -1.169629E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.6 deg | 2.62 | mm | 0.0524 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
