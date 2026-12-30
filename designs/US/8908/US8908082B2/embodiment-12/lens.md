# Miniature camera lens, 3 elements, 3.02 mm, f/3.21

- lens: US8908082B2/embodiment-12
- source: US8908082B2
- example: Embodiment 12, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 3.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 3 elements and 6 aspheric surfaces. The focal length is 3.02 mm at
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
| 2 | 1.489 | 0.777 | 1.53156 / 55.12 | 3 in the patent, element 1, asphere |
| 3 | -4.722 | 0.287 | air | 4 in the patent, asphere |
| 4 | -1.475 | 0.485 | 1.605957 / 26.92 | 5 in the patent, element 2, asphere |
| 5 | -1.657 | 0.34 | air | 6 in the patent, asphere |
| 6 | 1.461 | 0.485 | 1.53156 / 55.12 | 7 in the patent, element 3, asphere |
| 7 | 0.673 | 0.965 | air | 8 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.4378784 | -1.9881516E-02 | -1.7597595E-01 | 1.0469151E+00 | -5.4164721E+00 | 6.6086397E+00 | 1.3162915E+01 | -3.8894532E+01 |
| 3 | -0.999992980174 | 1.966576E-01 | -1.0271138E+00 | 2.248982E+00 | -4.3284795E+00 | 7.0373055E+00 | -1.5434794E+01 | 2.1385922E+01 |
| 4 | -9.1491126 | -8.2370032E-02 | -9.7205247E-02 | -7.9858599E-02 | -1.5147781E-01 | 7.8523296E-02 | 6.7552462E-01 | 6.8483699E-01 |
| 5 | -19.424038 | 1.2203629E-01 | -2.7300511E+00 | 6.8890059E+00 | -6.1695268E+00 | -3.0725066E-01 | 2.8950618E+00 | 1.880366E+00 |
| 6 | -251.00001 | 1.6670405E+00 | -7.0105523E+00 | 1.0372272E+01 | -6.2987924E+00 | -1.8315011E-02 | 1.0306667E+00 | 4.7162044E-01 |
| 7 | -3.9546863 | -3.8766876E-02 | -1.4093744E+00 | 3.0127377E+00 | -2.7991767E+00 | 1.167035E+00 | -4.6766719E-02 | -1.215835E-01 |

| surface | A10 |
|---|---|
| 2 | 2.3646319E+01 |
| 3 | -1.1675751E+01 |
| 4 | -2.0011078E+00 |
| 5 | -2.4652304E+00 |
| 6 | -3.8498325E-01 |
| 7 | 2.8562847E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.02 mm behind it,
  then element 1 0.02 mm back. So the stop is a ring around element 1, 0.02 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
