# Miniature camera lens, 4 elements, 4.527 mm

- lens: US7646552B2/embodiment-1
- source: US7646552B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.527
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Subminiature imaging
optical system". It has 4 elements and 8 aspheric surfaces. The focal length is 4.527 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.878 | 0.7 | 1.583 / 59.5 | element 1, asphere |
| 2 | -6.551 | 0.1 | air | asphere |
| 3 | -10.613 | 0.4 | 1.614 / 25.6 | element 2, asphere |
| 4 | 4.335 | 0.84 | air | asphere |
| 5 | -1.303 | 0.42 | 1.614 / 25.6 | element 3, asphere |
| 6 | -1.475 | 0.17 | air | asphere |
| 7 | 2.69 | 0.9 | 1.544 / 56.1 | element 4, asphere |
| 8 | 2.001 | 0.3 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.2 |  |
| 10 | infinity | 1.09511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.784 | 1.8251E-03 | -1.2618E-02 | -6.5211E-02 | 4.3236E-02 | -3.515E-02 | 0 |
| 2 | 20.506 | -3.4898E-02 | -7.211E-02 | -6.6523E-03 | 9.2343E-02 | -5.7511E-02 | 0 |
| 3 | 0 | 6.3988E-02 | -9.3312E-02 | 4.4775E-02 | 1.3317E-01 | -7.623E-02 | 0 |
| 4 | 17.235 | 7.7353E-02 | -6.3338E-02 | 5.8386E-03 | 3.8186E-02 | -1.6348E-02 | 0 |
| 5 | -5.9252 | -1.3951E-01 | 6.9603E-03 | -6.2959E-02 | 1.0194E-01 | -7.6569E-02 | 0 |
| 6 | -0.74952 | 1.847E-02 | -2.3288E-02 | 1.7085E-02 | 2.451E-03 | 7.2954E-05 | 0 |
| 7 | -23.215 | -8.8328E-02 | 3.0437E-02 | -4.9281E-03 | 4.0738E-04 | -1.2326E-05 | -3.9335E-07 |
| 8 | -10.372 | -5.4217E-02 | 1.1467E-02 | -2.4241E-03 | 2.666E-04 | -1.1931E-05 | -3.9225E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5273 | mm | 0.0181 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.1048 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
