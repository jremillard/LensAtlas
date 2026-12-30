# Miniature camera lens, 3 elements, 3.12 mm, f/3.21

- lens: US8908082B2/embodiment-9
- source: US8908082B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 3.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 3 elements and 6 aspheric surfaces. The focal length is 3.12 mm at
f/3.21.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.473 | 0.777 | 1.53156 / 55.12 | 3 in the patent, element 1, asphere |
| 3 | -4.205 | 0.287 | air | 4 in the patent, asphere |
| 4 | -1.475 | 0.485 | 1.605957 / 26.92 | 5 in the patent, element 2, asphere |
| 5 | -1.8 | 0.34 | air | 6 in the patent, asphere |
| 6 | 1.61 | 0.485 | 1.53156 / 55.12 | 7 in the patent, element 3, asphere |
| 7 | 0.712 | 0.989 | air | 8 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 4.4662667 | -3.4856921E-02 | -1.3079121E-01 | 7.3944405E-01 | -5.6547557E+00 | 6.5115968E+00 | 1.4080017E+01 | -3.4478847E+01 |
| 3 | -1.00000309089 | 1.8477177E-01 | -9.7599194E-01 | 2.0146693E+00 | -4.1209942E+00 | 7.4302427E+00 | -1.6571739E+01 | 2.2591368E+01 |
| 4 | -9.1491126 | -8.2370032E-02 | -9.7205247E-02 | -7.9858599E-02 | -1.5147781E-01 | 7.8523296E-02 | 6.7552462E-01 | 6.8483699E-01 |
| 5 | -45.228123 | -5.4430099E-02 | -2.4500921E+00 | 6.8002838E+00 | -6.1768146E+00 | -3.2403372E-01 | 2.9396123E+00 | 2.0337088E+00 |
| 6 | -371.47992 | 1.4912258E+00 | -6.7837368E+00 | 1.0297716E+01 | -6.3690944E+00 | 2.11297E-02 | 1.0452092E+00 | 5.2959383E-01 |
| 7 | -5.0065507 | 7.8380925E-02 | -1.6380052E+00 | 3.2215616E+00 | -2.9074321E+00 | 1.1919644E+00 | -4.0767028E-02 | -1.2597995E-01 |

| surface | A10 |
|---|---|
| 2 | 1.3556397E+01 |
| 3 | -1.2073581E+01 |
| 4 | -2.0011078E+00 |
| 5 | -2.6927028E+00 |
| 6 | -4.326614E-01 |
| 7 | 2.8685612E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.02 mm behind it,
  then element 1 0.02 mm back. So the stop is a ring around element 1, 0.02 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
