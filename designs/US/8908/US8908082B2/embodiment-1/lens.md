# Miniature camera lens, 4 elements, 3.09 mm, f/2.65

- lens: US8908082B2/embodiment-1
- source: US8908082B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging device and mobile
information terminal". It has 4 elements and 8 aspheric surfaces. The focal length is 3.09 mm at
f/2.65.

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
| 1 | infinity | -0.12 | air | 2 in the patent, stop |
| 2 | 1.152 | 0.415 | 1.536228 / 53.84 | 3 in the patent, element 1, asphere |
| 3 | -13.063 | 0.08 | air | 4 in the patent, asphere |
| 4 | -3.033 | 0.327 | 1.639891 / 23.63 | 5 in the patent, element 2, asphere |
| 5 | -7776.775 | 0.48 | air | 6 in the patent, asphere |
| 6 | -2.511 | 0.45 | 1.536228 / 53.84 | 7 in the patent, element 3, asphere |
| 7 | -1.232 | 0.633 | air | 8 in the patent, asphere |
| 8 | -6.468 | 0.3 | 1.536228 / 53.84 | 9 in the patent, element 4, asphere |
| 9 | 1.194 | 0.2 | air | 10 in the patent, asphere |
| 10 | infinity | 0.23 | 1.518249 / 64.14 | 11 in the patent |
| 11 | infinity | 0.267 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.517444 | -6.3014927E-02 | 9.4449566E-01 | -1.4331977E+00 | 1.2852829E+00 | -7.4990043E-01 | -1.1885159E+00 | 4.7457335E+00 |
| 3 | 0 | -4.6191443E-02 | 1.784998E-01 | -3.3300021E-01 | 2.3738649E-01 | -1.0395206E+00 | 7.0133998E-01 | -1.5810265E+00 |
| 4 | 0 | 2.1063587E-02 | 8.934341E-02 | 4.4378245E-01 | -2.5176008E-01 | -1.5961159E+00 | 3.7050351E-01 | 6.7537457E-01 |
| 5 | 0 | 4.4956708E-03 | 4.6179536E-01 | -4.367745E-01 | 4.7299708E-01 | 1.2735256E-01 | -8.0225627E-01 | -9.2956816E-02 |
| 6 | -11.000009 | -6.3305135E-02 | 6.1890633E-02 | 2.8149357E-02 | -3.5088281E-01 | 4.7967919E-02 | 4.0704739E-01 | -1.6589558E-01 |
| 7 | -1.9966445 | -1.1341495E-01 | 2.7203137E-01 | -4.2951375E-01 | 4.16134E-01 | -2.6018566E-01 | -8.2484474E-02 | 2.2402986E-01 |
| 8 | 0 | -4.2679854E-01 | 1.6266269E-01 | 1.103882E-02 | -5.9141012E-02 | -8.5070054E-02 | 9.9051557E-02 | 2.8099261E-02 |
| 9 | -3.3720568 | -5.5698891E-01 | 4.396712E-01 | -1.2026013E-01 | -6.4890159E-02 | 5.5868206E-02 | -3.2334003E-02 | 2.0407702E-02 |

| surface | A10 |
|---|---|
| 2 | -5.2884874E+00 |
| 3 | 1.5869174E+00 |
| 4 | 1.6658424E+00 |
| 5 | 1.2949321E+00 |
| 6 | -1.7628279E-01 |
| 7 | -2.7563368E-02 |
| 8 | -2.5942572E-02 |
| 9 | -5.6297501E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives a plane at the vertex of element 1, then the aperture stop 0.12 mm behind it,
  then element 1 0.12 mm back. So the stop is a ring around element 1, 0.12 mm behind its vertex.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
