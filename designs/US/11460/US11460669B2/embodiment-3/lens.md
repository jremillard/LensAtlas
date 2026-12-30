# Miniature camera lens, 6 elements, 5.931 mm, f/2.8

- lens: US11460669B2/embodiment-3
- source: US11460669B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.931
- f_number: 2.8
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +- +- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.931 mm at f/2.8, with a half field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.38 behind surface 1, as printed in the patent.
- Entrance pupil diameter 2.118.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.406 | 0.831 | 1.545 / 55.81 | element 1, asphere |
| 2 | -4.713 | 0.055 | air | asphere |
| 3 | -2.534 | 0.222 | 1.6613 / 20.37 | element 2, asphere |
| 4 | -3.477 | 0.097 | air | asphere |
| 5 | -7.281 | 0.225 | 1.545 / 55.81 | element 3, asphere |
| 6 | 2.27 | 0.338 | air | asphere |
| 7 | 2.572 | 0.198 | 1.545 / 55.81 | element 4, asphere |
| 8 | 1.847 | 0.801 | air | asphere |
| 9 | -5.834 | 0.368 | 1.64 / 23.54 | element 5, asphere |
| 10 | -4.193 | 0.759 | air | asphere |
| 11 | -3.877 | 0.829 | 1.545 / 55.81 | element 6, asphere |
| 12 | -15.003 | 0.261 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2494 | -1.8097E-02 | 7.8739E-02 | -1.5042E-01 | 1.5691E-01 | -6.7694E-02 | 0 | 0 |
| 2 | -88.264 | 1.695E-01 | 7.1974E-02 | -4.1368E-01 | 2.3389E-01 | -2.0687E-02 | 0 | 0 |
| 3 | -42.765 | 4.8556E-01 | -3.5482E-01 | -1.8147E-01 | 1.518E-01 | 4.2057E-02 | 0 | 0 |
| 4 | -34.625 | 1.1517E+00 | -1.4835E+00 | 3.0738E-01 | 9.0538E-01 | -6.5108E-01 | 0 | 0 |
| 5 | -87.694 | 1.1529E+00 | -2.2693E+00 | 2.1812E+00 | -7.0412E-01 | -3.0799E-01 | 0 | 0 |
| 6 | 5.3386 | 4.4052E-02 | -2.8707E-01 | -6.668E-01 | 1.8024E+00 | -1.3865E+00 | 0 | 0 |
| 7 | -90.433 | 1.2921E-02 | -1.5066E+00 | 2.4486E+00 | -1.8632E+00 | 4.8356E-01 | 0 | 0 |
| 8 | -16.473 | -4.2428E-02 | -4.5035E-01 | 7.9805E-01 | -3.8557E-01 | 3.7162E-02 | 0 | 0 |
| 9 | 8.6758 | -1.7321E-03 | 8.5594E-02 | -5.3772E-02 | 1.4123E-02 | -1.3347E-03 | 0 | 0 |
| 10 | -62.279 | -1.2316E-01 | 1.627E-01 | -7.6943E-02 | 1.6961E-02 | -1.4545E-03 | 0 | 0 |
| 11 | -52.355 | -2.1616E-01 | 1.7188E-01 | -9.5549E-02 | 3.3091E-02 | -6.3803E-03 | 6.393E-04 | -2.6928E-05 |
| 12 | -2.9865E+15 | -1.0980E-01 | 3.8948E-02 | -3.4959E-03 | -6.2131E-03 | 2.9711E-03 | -5.5273E-04 | 3.8479E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.931 | mm | 0.0391 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- F-number: the patent prints only the entrance pupil diameter.
- Surface 12: the patent prints K = -2.9865E+15. It makes the surface nearly flat outside the axis.
- The focal length 5.942 mm of the first reading belongs to another embodiment. The table of values
  prints 5.931 mm for embodiment 3; the lens table gives 5.965 mm.
