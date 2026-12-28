# Miniature camera lens, 8 elements, 6.062 mm, f/2.4

- lens: US11885935B2/embodiment-1
- source: US11885935B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.062
- f_number: 2.4
- half_field_deg: 22.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.062 mm at f/2.4, with a
half field of 22.15 degrees.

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
- Half field: 22.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.546 | air | stop in the patent, stop |
| 2 | 1.691 | 0.748 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 8.397 | 0.057 | air | 2 in the patent, asphere |
| 4 | 5.974 | 0.27 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 58.3 | 0.094 | air | 4 in the patent, asphere |
| 6 | 21.605 | 0.22 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.75 | 0.405 | air | 6 in the patent, asphere |
| 8 | 61.739 | 0.452 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 57.374 | 0.435 | air | 8 in the patent, asphere |
| 10 | -10.157 | 0.433 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | -8.634 | 0.056 | air | 10 in the patent, asphere |
| 12 | -10.779 | 0.559 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | -10.338 | 0.722 | air | 12 in the patent, asphere |
| 14 | -11.337 | 0.278 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 4.174 | 0.177 | air | 14 in the patent, asphere |
| 16 | -45.731 | 0.519 | 1.64 / 23.54 | 15 in the patent, element 8, asphere |
| 17 | -19.636 | 0.18 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.248 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11169 | 4.8226E-03 | -3.0912E-03 | 1.0965E-02 | -1.0868E-02 | 5.1942E-03 | 4.8237E-05 | -5.6015E-04 |
| 3 | -12.768 | -8.5451E-03 | -4.4841E-03 | -3.1062E-04 | 2.3393E-04 | 1.7073E-04 | 1.0309E-04 | 6.7331E-05 |
| 4 | -14.479 | -8.2092E-03 | -5.533E-03 | -3.1216E-03 | 8.6455E-04 | 1.9252E-03 | 1.2328E-03 | 2.7231E-04 |
| 5 | -601.51 | -2.5639E-02 | 9.7559E-03 | 2.0877E-01 | -3.4405E-01 | 2.2859E-01 | -6.2344E-02 | 8.2195E-03 |
| 6 | -394.44 | -1.0291E-01 | 2.0142E-01 | 1.4277E-01 | -5.5132E-01 | 4.7806E-01 | -1.6595E-01 | 1.7445E-02 |
| 7 | -1.9031 | -6.8235E-02 | 2.9065E-01 | -8.1224E-02 | -1.1961E-01 | 9.5952E-02 | 2.2253E-03 | -1.4617E-02 |
| 8 | 938.78 | -2.2758E-02 | 8.3304E-02 | 1.3326E-01 | -2.2962E-01 | 1.5065E-01 | -4.2952E-02 | 1.7817E-03 |
| 9 | 1000 | -2.946E-02 | 6.4232E-02 | 6.1753E-02 | -1.3578E-01 | 8.8436E-02 | -1.7403E-02 | -5.1795E-03 |
| 10 | -37.079 | -5.4125E-02 | 8.1926E-03 | -1.7504E-02 | -2.6188E-03 | -1.9875E-03 | -4.0823E-03 | 2.3469E-03 |
| 11 | 23.464 | -5.6336E-03 | -1.7563E-02 | -5.0879E-04 | -2.4103E-03 | 4.4018E-04 | 9.1435E-04 | 2.7066E-04 |
| 12 | 55.564 | -2.7049E-02 | 3.6312E-03 | 7.6134E-05 | 2.5796E-03 | 7.3076E-04 | 1.1989E-04 | -2.7209E-04 |
| 13 | 32.293 | -4.1517E-02 | 1.0618E-02 | 3.9763E-03 | -5.0758E-04 | -5.386E-05 | -1.1515E-05 | -2.3495E-05 |
| 14 | -224.93 | -1.703E-01 | -2.2553E-02 | 7.5458E-02 | -3.5009E-02 | 3.1339E-03 | 1.5903E-03 | -3.0334E-04 |
| 15 | 0.97396 | -1.7574E-01 | 3.1976E-02 | 3.2117E-02 | -2.7315E-02 | 8.8456E-03 | -1.3812E-03 | 8.7949E-05 |
| 16 | -999.33 | -9.9526E-02 | 9.5896E-02 | -4.929E-02 | 1.3961E-02 | -2.3275E-03 | 2.2447E-04 | -9.7393E-06 |
| 17 | 24.601 | -8.4212E-02 | 6.9707E-02 | -3.1769E-02 | 8.053E-03 | -1.1753E-03 | 9.1261E-05 | -2.714E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.062 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.15 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
