# Miniature camera lens, 5 elements, 2.555 mm, f/2

- lens: US9927595B2/embodiment-4
- source: US9927595B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.555
- f_number: 2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.555 mm at f/2, with a half field of
41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6796 | 0.3405 | 1.544 / 56.1 | element 1, asphere |
| 2 | -4.1385 | 0.02 | air | asphere |
| 3 | infinity | 0.0199 | air | stop |
| 4 | 2.8044 | 0.2 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.1158 | 0.2821 | air | asphere |
| 6 | 6.1565 | 0.3205 | 1.544 / 56.1 | element 3, asphere |
| 7 | -7.4985 | 0.445 | air | asphere |
| 8 | -2.8115 | 0.4753 | 1.544 / 56.1 | element 4, asphere |
| 9 | -0.7672 | 0.2695 | air | asphere |
| 10 | 24.9216 | 0.297 | 1.582 / 30.2 | element 5, asphere |
| 11 | 0.8717 | 0.3985 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2566 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.54255 | -2.1033E-02 | -7.9912E-02 | 2.1524E-01 | -5.0824E-02 | -1.041E+00 | 6.5694E-01 | 4.0672E-01 |
| 2 | -13.044 | 1.1591E-01 | 5.302E-02 | -5.769E-01 | 2.6129E-01 | 0 | 0 | 0 |
| 4 | -73.607 | 2.5467E-02 | 6.12E-01 | -2.1788E+00 | 2.0538E+00 | -2.6718E-01 | 0 | 0 |
| 5 | -7.0628 | 3.3995E-02 | 5.0809E-01 | -1.2817E+00 | 5.0965E-01 | 1.523E+00 | -2.0862E+00 | 7.2356E-01 |
| 6 | -70.494 | -1.505E-01 | 1.3562E-01 | -5.8089E-02 | 2.3831E-01 | 5.3146E-01 | -5.0504E-01 | -7.8466E-02 |
| 7 | 23.069 | -1.3394E-01 | 9.3223E-03 | -1.6912E-01 | 1.9707E-01 | 3.8709E-01 | -4.8903E-01 | 5.5613E-01 |
| 8 | 0 | 4.748E-03 | -4.9994E-03 | 6.9145E-02 | -1.4701E-01 | -4.8372E-03 | 6.8039E-02 | -1.3239E-02 |
| 9 | -3.7978 | -1.7158E-01 | 2.9052E-01 | -1.5408E-01 | 5.1273E-03 | 2.1992E-02 | -1.8385E-03 | -2.9307E-03 |
| 10 | 90 | -1.3109E-01 | 3.352E-02 | 3.0882E-03 | -1.2914E-03 | -6.1803E-05 | 6.41E-05 | -1.8627E-05 |
| 11 | -6.1992 | -1.1826E-01 | 4.9462E-02 | -1.7089E-02 | 2.7101E-03 | -1.3841E-04 | -3.7874E-06 | 5.82E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.555 | mm | 0.0102 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1, 5, 6, 7, 8, 9, 10 and 11 were missing or had been read wrongly.
