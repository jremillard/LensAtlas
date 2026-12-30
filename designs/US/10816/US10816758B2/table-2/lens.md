# Miniature camera lens, 5 elements, 3.851 mm

- lens: US10816758B2/table-2
- source: US10816758B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.851
- f_number: not given
- half_field_deg: 38.905
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.851 mm, with a half field of 38.905
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: -0.4 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 1.88777.
- Half field: 38.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.229 | 0.665 | 1.544 / 56 | element 1, asphere |
| 2 | 4.966 | 0.058 | air | asphere |
| 3 | 12.303 | 0.23 | 1.661 / 20.4 | element 2, asphere |
| 4 | 3.641 | 0.288 | air | asphere |
| 5 | 38.167 | 0.253 | 1.661 / 20.4 | element 3, asphere |
| 6 | 6.334 | 0.172 | air | asphere |
| 7 | -10.151 | 0.276 | 1.636 / 24 | element 4, asphere |
| 8 | -3.639 | 0.605 | air | asphere |
| 9 | 3.32 | 0.732 | 1.535 / 56.1 | element 5, asphere |
| 10 | 1.675 | 0.4747 | air | asphere |
| 11 | infinity | 0.21 | air | stop |
| 12 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.4062 | 5.4948E-01 | -9.8772E-01 | 1.9411E+00 | -2.2266E+00 | -2.6033E-01 | 5.0776E+00 | -7.3263E+00 |
| 2 | -39.374 | -1.2985E-01 | 3.816E-01 | -1.1107E+00 | 2.0516E+00 | -1.5401E+00 | -1.6824E-01 | -4.8439E-01 |
| 3 | -423.29 | -8.4786E-02 | 1.9268E-01 | 5.2537E-01 | -1.237E+00 | -4.8119E+00 | 2.8137E+01 | -5.5947E+01 |
| 4 | 0.1669 | 6.0005E-02 | -3.1043E-01 | 3.6296E+00 | -9.1263E+00 | -1.4458E+01 | 1.533E+02 | -4.0403E+02 |
| 5 | 251.21 | -2.6798E-01 | -7.9768E-02 | 3.3155E+00 | -2.1842E+01 | 5.9381E+01 | -4.7042E+01 | -1.0468E+02 |
| 6 | -510.62 | -1.276E-01 | -2.5631E-01 | 1.2933E+00 | -4.326E+00 | 5.9198E+00 | 1.4677E-03 | -9.7817E+00 |
| 7 | 64.754 | -4.0209E-01 | 7.3864E-01 | -7.8048E-01 | -7.6512E-01 | 2.7553E+00 | -2.7069E+00 | 3.0174E-01 |
| 8 | -70 | -5.1848E-01 | 9.3481E-01 | -1.2344E+00 | 1.1037E+00 | -4.417E-01 | -7.4175E-02 | 1.1931E-01 |
| 9 | -31.45 | -2.7684E-01 | 1.5675E-01 | -4.3113E-02 | 6.0007E-03 | -5.5872E-05 | -1.3744E-04 | 2.5455E-05 |
| 10 | -9.4498 | -1.1394E-01 | 4.4911E-02 | -1.3163E-02 | 2.0917E-03 | -7.1745E-05 | -3.0548E-05 | 2.9186E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 4.62E+00 | -1.1488E+00 |
| 2 | 2.276E+00 | -1.3739E+00 |
| 3 | 5.1668E+01 | -1.8581E+01 |
| 4 | 4.8794E+02 | -2.3056E+02 |
| 5 | 2.4563E+02 | -1.4676E+02 |
| 6 | 1.0909E+01 | -3.8179E+00 |
| 7 | 1.2852E+00 | -6.2319E-01 |
| 8 | -2.9831E-02 | 1.1258E-03 |
| 9 | -2.0767E-06 | 6.5573E-08 |
| 10 | 3.4987E-07 | -4.3254E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.851 | mm | 0.0154 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
- The aspheric terms of surface 10 were lost, because the patent calls its row "R1" a second time;
  they were added in the second check. With them real rays focus sharply over the whole field,
  somewhat better with the printed constant read as 1 + K than as K.
