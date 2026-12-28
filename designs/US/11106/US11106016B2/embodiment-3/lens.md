# Miniature camera lens, 6 elements, 3.561 mm, f/2.2

- lens: US11106016B2/embodiment-3
- source: US11106016B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.561
- f_number: 2.2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising sixth lenses of -+++-+ refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.561 mm at f/2.2, with a half field of 39.9 degrees.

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
- Half field: 39.895 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.008 | 0.213 | 1.661 / 20.373 | 1 in the patent, element 1, asphere |
| 3 | 1.372 | 0.041 | air | 2 in the patent, asphere |
| 4 | 1.531 | 0.501 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 13.503 | 0.171 | air | 4 in the patent, asphere |
| 6 | 2.12 | 0.247 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 3.146 | 0.487 | air | 6 in the patent, asphere |
| 8 | -3.903 | 0.335 | 1.883 / 40.765 | 7 in the patent, element 4, asphere |
| 9 | -2.376 | 0.426 | air | 8 in the patent, asphere |
| 10 | -0.814 | 0.225 | 1.893 / 20.362 | 9 in the patent, element 5, asphere |
| 11 | -1.121 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.563 | 0.905 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.363 | 0.81 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4887 | -1.1712E-01 | 3.4676E-02 | -6.5435E-02 | 1.8138E-03 | 1.67E-02 | 8.4727E-02 | -7.8653E-02 |
| 3 | -2.4705 | -1.4697E-01 | 1.8385E-01 | -2.729E-01 | -1.725E-01 | 4.1056E-01 | 2.8815E-01 | -4.2584E-01 |
| 4 | 1.1183 | -1.8138E-01 | 1.5016E-01 | -2.1481E-01 | -1.8893E-01 | 1.8335E-01 | 4.5713E-01 | -3.9139E-01 |
| 5 | -130 | -1.923E-01 | 1.6539E-01 | -1.2519E-01 | 1.0054E-01 | -2.9863E-02 | -1.809E-01 | 2.5755E-01 |
| 6 | -4.0149 | -1.914E-01 | 1.0916E-02 | -9.4035E-02 | 1.4254E-01 | 3.7105E-02 | -2.3353E-01 | 1.4438E-01 |
| 7 | -1.5224 | -9.2355E-02 | -1.3157E-01 | -2.4696E-02 | 1.5797E-01 | -7.9985E-02 | -1.5161E-01 | 1.099E-01 |
| 8 | 0 | -1.293E-01 | -2.7023E-03 | -7.4334E-02 | -3.1521E-02 | 4.2823E-02 | 5.2856E-02 | -1.3906E-02 |
| 9 | 2.8622 | -9.5925E-02 | 2.573E-02 | -5.7978E-03 | -2.3543E-02 | 1.8788E-02 | 1.8082E-02 | 2.2683E-03 |
| 10 | -4.3962 | -6.6549E-02 | 1.4246E-02 | -2.8538E-02 | 8.7998E-03 | 1.046E-02 | -6.8686E-03 | -7.6836E-04 |
| 11 | -4.3781 | 1.1836E-02 | -2.4185E-02 | 5.2495E-03 | 5.5835E-04 | -2.4865E-04 | 1.1171E-04 | -2.3745E-05 |
| 12 | -12.393 | -1.2099E-01 | 1.8896E-02 | 4.7054E-04 | 8.7428E-05 | -1.8484E-05 | -1.8749E-05 | 2.4089E-06 |
| 13 | -5.4989 | -5.2877E-02 | 1.227E-02 | -2.3642E-03 | 2.1908E-04 | -4.562E-06 | -1.4558E-06 | 1.066E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.561 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.895 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
