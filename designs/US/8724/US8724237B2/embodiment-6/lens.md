# Miniature camera lens, 6 elements, 3.98 mm, f/2

- lens: US8724237B2/embodiment-6
- source: US8724237B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.98 mm at f/2, with a half
field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.74 | 0.407 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.091 | 0.069 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | 3.475 | 0.567 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.968 | 0.034 | air | asphere |
| 6 | 121.547 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.728 | 0.422 | air | asphere |
| 8 | 3.521 | 0.28 | 1.634 / 23.8 | element 4, asphere |
| 9 | 3.844 | 0.279 | air | asphere |
| 10 | -4.692 | 0.713 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.916 | 0.05 | air | asphere |
| 12 | -100 | 0.679 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.021 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.2098 | -1.8519E-02 | -2.023E-02 | 1.0184E-02 | -2.4708E-02 | 2.0378E-02 | -4.0529E-03 | 0 |
| 2 | -6.9313 | -1.5441E-01 | 5.8544E-03 | 4.7464E-02 | -5.4939E-03 | -1.7126E-02 | 9.3836E-03 | 0 |
| 4 | -4.5659 | -1.1973E-01 | -5.0307E-02 | 1.2162E-01 | -3.167E-02 | -1.7285E-02 | 7.9347E-04 | 0 |
| 5 | -28.348 | -1.0829E-02 | -2.3831E-01 | 3.9308E-01 | -3.6054E-01 | 1.6303E-01 | -3.1232E-02 | 0 |
| 6 | -30 | -2.5309E-02 | -8.8284E-02 | 1.1346E-01 | -1.1656E-01 | 4.2188E-02 | 7.2134E-04 | 0 |
| 7 | -9.4122 | -7.5662E-02 | 1.382E-01 | -2.2694E-01 | 1.8063E-01 | -7.5874E-02 | 1.3138E-02 | 0 |
| 8 | -2.2393 | -1.3763E-01 | 3.336E-02 | 1.5188E-02 | -3.1864E-02 | 2.5824E-02 | -7.0537E-03 | 0 |
| 9 | 1.0835 | -1.2107E-01 | 2.9806E-03 | 2.5552E-02 | -2.8488E-02 | 1.8235E-02 | -3.9071E-03 | 6.5294E-05 |
| 10 | -23.11 | 1.5502E-02 | -1.77E-02 | -2.0206E-02 | 4.422E-02 | -2.4889E-02 | 5.7094E-03 | -5.0522E-04 |
| 11 | -3.892 | -5.37E-02 | 2.4501E-02 | -2.7409E-02 | 3.9834E-02 | -1.804E-02 | 3.1522E-03 | -1.8606E-04 |
| 12 | -1 | -1.6554E-02 | -1.3071E-01 | 1.3288E-01 | -6.7007E-02 | 1.7186E-02 | -1.7247E-03 | 1.5615E-06 |
| 13 | -6.338 | -6.2247E-02 | 1.9006E-02 | -4.1922E-03 | 3.9258E-04 | 1.6708E-05 | -6.8188E-06 | 4.2075E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
