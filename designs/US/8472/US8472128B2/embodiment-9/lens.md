# Miniature camera lens, 6 elements, 3.11 mm, f/2.6

- lens: US8472128B2/embodiment-9
- source: US8472128B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: 2.6
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.11 mm at f/2.6, with a
half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.088 | air | stop |
| 2 | 3.1694 | 0.585 | 1.583 / 46.5 | element 1, asphere |
| 3 | -2.61069 | 0.137 | air | asphere |
| 4 | -10.4321 | 0.265 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.66922 | 0.129 | air | asphere |
| 6 | 2.35434 | 0.376 | 1.535 / 56.3 | element 3, asphere |
| 7 | 3.5205 | 0.27 | air | asphere |
| 8 | -5.71 | 0.28 | 1.583 / 30.2 | element 4, asphere |
| 9 | 5.3001 | 0.1 | air | asphere |
| 10 | 2.89333 | 0.678 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.67766 | 0.08 | air | asphere |
| 12 | 3.9758 | 0.3 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.5215 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20 | -8.21612E-03 | -2.07766E-01 | 1.75482E-01 | -5.52276E-01 | 2.65395E-01 | -9.01784E-03 |
| 3 | 0.431301 | -1.32051E-01 | -1.54855E-01 | 8.50588E-02 | 2.34028E-02 | -1.15848E-01 | 2.89843E-02 |
| 4 | 3 | -5.41573E-02 | -2.20397E-01 | 4.13782E-01 | -6.373E-01 | 9.44473E-01 | -5.03563E-01 |
| 5 | -16.8749 | 1.23465E-02 | -4.24505E-02 | 1.30176E-01 | -3.6944E-01 | 3.87016E-01 | -1.31105E-01 |
| 6 | -14.0273 | -8.00814E-02 | -2.14315E-02 | 2.54752E-01 | -3.10802E-01 | 1.27767E-01 | 0 |
| 7 | 3 | -6.06045E-02 | -1.22158E-01 | 1.28985E-01 | -7.76886E-02 | 1.8711E-02 | 0 |
| 8 | 25.0887 | 5.64813E-02 | 6.24027E-02 | -2.35509E-01 | 2.75929E-01 | -1.81762E-01 | 5.09291E-02 |
| 9 | -20 | -1.3675E-01 | 4.97733E-03 | 2.62172E-02 | 9.08476E-03 | -5.77889E-03 | 0 |
| 10 | 0.848354 | -4.63454E-02 | 1.44556E-03 | -6.0647E-04 | 3.59554E-03 | -1.82244E-03 | 0 |
| 11 | -5.42491 | 5.41744E-02 | 1.26532E-01 | -1.28553E-01 | 6.35009E-02 | -1.79541E-02 | 2.17995E-03 |
| 12 | -1 | -1.14598E-01 | -2.03441E-02 | 3.35986E-02 | -5.97963E-03 | -1.61104E-03 | 4.44866E-04 |
| 13 | -4.54296 | -9.05719E-02 | 3.14118E-02 | -9.32199E-03 | 1.96211E-03 | -2.8473E-04 | 1.55268E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0015 mm, and at least 0.0998 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
