# Miniature camera lens, 6 elements, 3.96 mm, f/1.96

- lens: US10295793B2/embodiment-5
- source: US10295793B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 1.96
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., LTD from the patent "Camera lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.96 mm at f/1.96.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.58.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5527 | 0.5756 | 1.544 / 56.11 | element 1, asphere |
| 2 | 4.5314 | 0.0668 | air | asphere |
| 3 | 2.9058 | 0.225 | 1.651 / 21.52 | element 2, asphere |
| 4 | 2.1234 | 0.2999 | air | asphere |
| 5 | 8.5458 | 0.4224 | 1.535 / 55.8 | element 3, asphere |
| 6 | -17.5072 | 0.2491 | air | asphere |
| 7 | -2.5126 | 0.3 | 1.651 / 21.52 | element 4, asphere |
| 8 | -2.953 | 0.1352 | air | asphere |
| 9 | 12.0546 | 0.3758 | 1.535 / 55.8 | element 5, asphere |
| 10 | -589.4029 | 0.3106 | air | asphere |
| 11 | 2.446 | 0.6983 | 1.535 / 55.8 | element 6, asphere |
| 12 | 1.4092 | 0.6254 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.2358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0062 | 2.5918E-02 | 5.5567E-02 | -1.8517E-01 | 3.975E-01 | -4.9676E-01 | 3.2878E-01 | -9.5524E-02 |
| 2 | -3.3353 | -2.1398E-01 | 3.5598E-01 | -2.5683E-01 | -1.5899E-01 | 4.4196E-01 | -3.3449E-01 | 8.701E-02 |
| 3 | -0.4395 | -3.1693E-01 | 5.256E-01 | -3.9607E-01 | 1.2353E-01 | -8.3233E-02 | 1.6509E-01 | -8.4579E-02 |
| 4 | 0.4524 | -1.5931E-01 | 2.5873E-01 | -6.3547E-02 | -1.2987E-01 | 5.7393E-02 | 1.5269E-01 | -7.954E-02 |
| 5 | -0.999 | -8.1614E-02 | 5.0339E-02 | -3.1834E-01 | 6.0835E-01 | -5.4596E-01 | 4.2817E-02 | 1.6626E-01 |
| 6 | -1.0001 | -8.1042E-02 | 1.1272E-01 | -3.4788E-01 | 3.2556E-01 | -7.0829E-02 | -9.6216E-02 | 6.0695E-02 |
| 7 | -1.3193 | -1.243E-01 | 4.4538E-01 | -9.5244E-01 | 1.1858E+00 | -8.0801E-01 | 2.884E-01 | -4.4186E-02 |
| 8 | -1.6211 | -3.6851E-02 | 1.4466E-01 | -4.232E-01 | 5.7609E-01 | -3.5807E-01 | 1.0422E-01 | -1.164E-02 |
| 9 | 14.5392 | 2.5678E-01 | -3.9213E-01 | 3.1649E-01 | -2.1166E-01 | 9.8954E-02 | -2.7613E-02 | 3.3715E-03 |
| 10 | 0.2986 | 1.4291E-01 | -6.7793E-02 | -4.427E-02 | 4.7483E-02 | -1.8132E-02 | 3.275E-03 | -2.3144E-04 |
| 11 | -0.9205 | -2.6971E-01 | 9.8649E-02 | -1.9975E-02 | 2.7735E-03 | -2.8737E-04 | 2.0204E-05 | -6.7592E-07 |
| 12 | -1.0267 | -2.5556E-01 | 1.2203E-01 | -4.6321E-02 | 1.1261E-02 | -1.5963E-03 | 1.1974E-04 | -3.6602E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.05 | mm | 0.0324 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -13.56 | mm | 0.108 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 10.76 | mm | 0.0861 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | -35.17 | mm | 0.281 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | 22.01 | mm | 0.176 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -8.1 | mm | 0.0648 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image height is TTL divided by TTL/ImgH of the patent (4.73 / 1.322).
