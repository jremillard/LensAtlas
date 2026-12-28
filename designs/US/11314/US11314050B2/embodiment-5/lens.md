# Miniature camera lens, 8 elements, 5.18 mm, f/1.4

- lens: US11314050B2/embodiment-5
- source: US11314050B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 1.4
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 5.18 mm at f/1.4, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.543 | air | stop |
| 2 | 3.682 | 0.804 | 1.545 / 56.1 | element 1, asphere |
| 3 | -122.745 | 0.035 | air | asphere |
| 4 | 2.901 | 0.32 | 1.669 / 19.5 | element 2, asphere |
| 5 | 2.124 | 0.477 | air | asphere |
| 6 | infinity | -0.111 | air |  |
| 7 | 6.193 | 0.367 | 1.544 / 56 | element 3, asphere |
| 8 | 7.343 | 0.115 | air | asphere |
| 9 | infinity | 0.195 | air |  |
| 10 | 7.026 | 0.35 | 1.669 / 19.5 | element 4, asphere |
| 11 | 5.164 | 0.097 | air | asphere |
| 12 | 18.4 | 1.1 | 1.544 / 56 | element 5, asphere |
| 13 | -4.152 | 0.108 | air | asphere |
| 14 | -1.834 | 0.42 | 1.584 / 28.2 | element 6, asphere |
| 15 | -3.017 | 0.035 | air | asphere |
| 16 | 1.949 | 0.614 | 1.544 / 56 | element 7, asphere |
| 17 | 4.293 | 0.673 | air | asphere |
| 18 | 3.739 | 0.5 | 1.534 / 55.9 | element 8, asphere |
| 19 | 1.725 | 0.8 | air | asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 |  |
| 21 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.38301 | 3.3457E-03 | 5.3209E-04 | 5.5213E-05 | -4.2169E-04 | 2.8564E-04 | -6.9022E-05 | 6.125E-06 |
| 3 | 0 | 3.108E-02 | -4.0668E-02 | 3.1959E-02 | -1.5322E-02 | 4.5562E-03 | -7.7228E-04 | 5.6791E-05 |
| 4 | 0 | -1.1795E-02 | -2.8434E-02 | 8.4738E-03 | 4.2272E-03 | -3.9783E-03 | 1.0982E-03 | -1.0458E-04 |
| 5 | 0 | -4.7194E-02 | 3.9451E-03 | -2.7541E-02 | 2.6183E-02 | -1.3431E-02 | 3.6485E-03 | -3.9543E-04 |
| 7 | -12.701 | -9.3118E-03 | 1.4574E-02 | -2.103E-02 | 8.5561E-03 | -9.1632E-04 | 1.3193E-05 | 0 |
| 8 | -9.9618 | -3.2069E-02 | 8.7149E-03 | 3.4697E-03 | -1.9207E-02 | 1.7476E-02 | -6.0516E-03 | 7.4493E-04 |
| 10 | 12.423 | -6.7989E-02 | 1.6834E-02 | -6.9501E-03 | -1.7436E-02 | 1.9061E-02 | -7.0389E-03 | 8.6756E-04 |
| 11 | 0.13203 | -6.6548E-02 | 2.7006E-02 | 1.2512E-02 | -3.876E-02 | 2.8809E-02 | -1.0334E-02 | 1.8573E-03 |
| 12 | 88.6 | -4.5475E-02 | 1.6774E-02 | 1.7014E-02 | -2.3155E-02 | 7.1384E-03 | 1.3147E-03 | -1.2739E-03 |
| 13 | -0.88185 | -2.8815E-02 | -3.8965E-02 | 3.4192E-02 | -5.4432E-04 | -1.1288E-02 | 6.5272E-03 | -1.7663E-03 |
| 14 | -0.96984 | 9.9388E-02 | -1.1724E-01 | 9.7748E-02 | -4.9187E-02 | 1.6068E-02 | -3.3711E-03 | 4.295E-04 |
| 15 | -0.80226 | 9.8134E-04 | -1.5649E-02 | 2.2429E-02 | -1.5236E-02 | 6.071E-03 | -1.3937E-03 | 1.8129E-04 |
| 16 | -1.0014 | -3.5806E-02 | -1.2874E-03 | -5.6061E-03 | 4.6488E-03 | -1.7886E-03 | 3.7546E-04 | -4.3285E-05 |
| 17 | -0.75632 | 8.9864E-02 | -8.4239E-02 | 3.5938E-02 | -1.0054E-02 | 1.859E-03 | -2.203E-04 | 1.5989E-05 |
| 18 | -2.6306 | -1.0128E-01 | 1.1717E-02 | 2.5804E-03 | -8.5251E-04 | 1.0234E-04 | -6.2547E-06 | 1.7796E-07 |
| 19 | -0.924 | -1.384E-01 | 4.1232E-02 | -1.0109E-02 | 1.8994E-03 | -2.4794E-04 | 2.1003E-05 | -1.0886E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -1.3525E-04 | 0 |
| 12 | 2.846E-04 | -2.2209E-05 |
| 13 | 2.4374E-04 | -1.371E-05 |
| 14 | -2.9663E-05 | 8.3048E-07 |
| 15 | -1.2446E-05 | 3.5052E-07 |
| 16 | 2.5712E-06 | -6.1554E-08 |
| 17 | -6.4628E-07 | 1.1144E-08 |
| 18 | -7.1276E-10 | -4.7919E-11 |
| 19 | 3.1204E-08 | -3.779E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.58 | mm | 0.0526 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.19 | mm | 0.114 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 65.33 | mm | 0.523 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.5 | mm | 0.252 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.22 | mm | 0.0738 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
