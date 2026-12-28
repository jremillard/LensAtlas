# Miniature camera lens, 6 elements, 6.432 mm, f/2.6

- lens: US11803038B2/embodiment-5
- source: US11803038B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.432
- f_number: 2.6
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.432 mm at f/2.6, with a half field
of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.409 | air | stop in the patent, stop |
| 2 | 1.958 | 1.331 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -12.55 | 0.112 | air | 2 in the patent, asphere |
| 4 | 31.82 | 0.245 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.528 | 1.282 | air | 4 in the patent, asphere |
| 6 | -6.863 | 0.179 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -240.765 | 0.154 | air | 6 in the patent, asphere |
| 8 | 1.573 | 0.15 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 1.556 | 0.599 | air | 8 in the patent, asphere |
| 10 | -4.119 | 0.675 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | -1.778 | 0.03 | air | 10 in the patent, asphere |
| 12 | -2.014 | 0.239 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 50.381 | 0.207 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.673 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34047 | 6.7788E-03 | -1.2277E-02 | 1.943E-02 | -1.7335E-02 | 9.6596E-03 | -3.4322E-03 | 7.3023E-04 |
| 3 | 22.386 | -4.9036E-06 | -1.4715E-03 | 6.933E-03 | -1.8553E-03 | -1.7392E-03 | 1.0114E-03 | -1.1826E-04 |
| 4 | 99 | -1.6963E-02 | 2.8429E-02 | -4.4589E-02 | 7.4274E-02 | -7.4216E-02 | 4.6822E-02 | -1.6051E-02 |
| 5 | -2.7501 | -2.8717E-02 | 3.1259E-01 | -1.0347E+00 | 2.0333E+00 | -2.3937E+00 | 1.7315E+00 | -7.5689E-01 |
| 6 | 31.584 | 1.5336E-01 | -2.9894E-01 | 9.6986E-01 | -2.2724E+00 | 3.3656E+00 | -3.1765E+00 | 1.8338E+00 |
| 7 | 99 | 4.6536E-02 | 7.8393E-02 | -4.3529E-01 | 9.3739E-01 | -1.2511E+00 | 9.7721E-01 | -4.3637E-01 |
| 8 | -4.598 | -2.0177E-01 | -2.5955E-01 | 1.2996E+00 | -3.4368E+00 | 5.751E+00 | -6.1423E+00 | 4.0582E+00 |
| 9 | -14.974 | 2.1047E-01 | -1.5017E+00 | 4.0811E+00 | -7.3223E+00 | 8.8409E+00 | -7.011E+00 | 3.495E+00 |
| 10 | 9.0544 | 1.063E-03 | -1.7418E-01 | 3.1721E-01 | -3.9379E-01 | 3.57E-01 | -2.4183E-01 | 1.1545E-01 |
| 11 | -0.32654 | 2.3934E-01 | -7.2584E-01 | 1.0593E+00 | -9.172E-01 | 4.7623E-01 | -1.4701E-01 | 2.6896E-02 |
| 12 | -0.46853 | 7.8566E-02 | -5.4007E-01 | 1.0308E+00 | -1.0526E+00 | 6.3825E-01 | -2.355E-01 | 5.1816E-02 |
| 13 | 660.19 | -2.5348E-01 | 3.568E-01 | -3.3596E-01 | 2.0625E-01 | -7.8728E-02 | 1.6318E-02 | -1.006E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.8651E-05 | 8.0638E-07 |
| 3 | 4.1545E-04 | -6.394E-05 |
| 4 | 2.1916E-03 | 3.4129E-04 |
| 5 | 1.8692E-01 | -1.9526E-02 |
| 6 | -5.8819E-01 | 8.0125E-02 |
| 7 | 1.0194E-01 | -9.3813E-03 |
| 8 | -1.4935E+00 | 2.3231E-01 |
| 9 | -9.8682E-01 | 1.1982E-01 |
| 10 | -3.4707E-02 | 4.7059E-03 |
| 11 | -3.2751E-03 | 2.9066E-04 |
| 12 | -6.2302E-03 | 3.1364E-04 |
| 13 | -2.1025E-04 | 3.0035E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.432 | mm | 0.0257 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.0 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
