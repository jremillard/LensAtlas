# Miniature camera lens, 6 elements, 4.101 mm, f/1.75

- lens: US11333853B2/embodiment-2
- source: US11333853B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.101
- f_number: 1.75
- half_field_deg: 43.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.101 mm at f/1.75, with a half field
of 43.88 degrees.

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
- Half field: 43.875 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.385 | air | stop in the patent, stop |
| 2 | 2.15 | 0.476 | 1.5467 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.046 | 0.488 | air | 2 in the patent, asphere |
| 4 | -2.086 | 0.15 | 1.6781 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -2.146 | 0.065 | air | 4 in the patent, asphere |
| 6 | 16.096 | 0.357 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.982 | 0.097 | air | 6 in the patent, asphere |
| 8 | -2.432 | 0.266 | 1.6516 / 22.54 | 7 in the patent, element 4, asphere |
| 9 | 11.684 | 0.312 | air | 8 in the patent, asphere |
| 10 | 1.244 | 0.355 | 1.6464 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 1.456 | 1.127 | air | 10 in the patent, asphere |
| 12 | 1.612 | 0.744 | 1.5467 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 1.504 | 0.88 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.164 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.31561 | 1.0105E-01 | -1.9155E-01 | 2.6847E-01 | -1.8621E-01 | -8.6196E-03 | 7.5907E-02 | -3.6858E-03 |
| 3 | 2.714 | -4.1163E-02 | 3.2779E-01 | -6.4259E-01 | 5.3537E-01 | -2.6185E-01 | 2.301E-01 | -1.7802E-01 |
| 4 | -10.182 | 5.7305E-03 | 2.7452E-01 | -6.292E-01 | 8.1296E-01 | -1.0055E+00 | 1.004E+00 | -5.7406E-01 |
| 5 | -24.588 | 3.9992E-02 | 1.0756E-01 | -3.1588E-01 | 7.0309E-01 | -1.199E+00 | 1.1794E+00 | -6.4118E-01 |
| 6 | -75.473 | -7.4136E-02 | 1.9986E-02 | 1.4047E-01 | -6.7379E-01 | 1.6979E+00 | -2.1364E+00 | 1.3597E+00 |
| 7 | -16.125 | -1.8501E-01 | 2.7553E-01 | -7.2818E-02 | -3.4373E-01 | 7.1607E-01 | -7.168E-01 | 3.9363E-01 |
| 8 | -44.819 | 4.3715E-03 | 2.0551E-01 | -2.7149E-01 | 2.1152E-01 | -1.3135E-01 | 5.9526E-02 | -1.8747E-02 |
| 9 | 27.687 | -3.6259E-02 | 3.2069E-02 | 1.7494E-02 | -4.4423E-02 | 3.1274E-02 | -1.513E-02 | 5.0718E-03 |
| 10 | -8.6182 | 4.9824E-02 | -8.5778E-02 | 8.788E-02 | -6.1802E-02 | 2.8125E-02 | -8.0486E-03 | 1.3848E-03 |
| 11 | -11.477 | 3.674E-02 | -5.1718E-02 | 4.0978E-02 | -2.2859E-02 | 8.4284E-03 | -1.9935E-03 | 2.9005E-04 |
| 12 | -4.6976 | -2.611E-02 | 1.251E-03 | -4.8801E-03 | 2.5407E-03 | -5.9482E-04 | 8.6993E-05 | -9.0185E-06 |
| 13 | -0.92477 | -1.0974E-01 | 3.1255E-02 | -9.8703E-03 | 2.386E-03 | -3.9947E-04 | 4.5582E-05 | -3.5022E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.1882E-02 | 1.1415E-02 |
| 3 | 8.9682E-03 | 2.5741E-02 |
| 4 | 1.1906E-01 | 9.6189E-03 |
| 5 | 1.8156E-01 | -2.1219E-02 |
| 6 | -4.097E-01 | 4.2947E-02 |
| 7 | -1.1479E-01 | 1.4283E-02 |
| 8 | 3.8488E-03 | -2.9224E-04 |
| 9 | -8.7458E-04 | 5.2487E-05 |
| 10 | -1.2944E-04 | 4.9793E-06 |
| 11 | -2.3524E-05 | 8.1033E-07 |
| 12 | 2.814E-07 | 2.4538E-08 |
| 13 | 1.6362E-07 | -3.4868E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.101 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.875 deg | 4 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.8877): the printed height is that without distortion.
