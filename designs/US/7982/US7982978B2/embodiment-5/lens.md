# Telephoto lens, 4 elements, 5.54 mm, f/3.03

- lens: US7982978B2/embodiment-5
- source: US7982978B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 3.03
- half_field_deg: 5.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Tamron Co., Ltd. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 5.54 mm at f/3.03, with a half field of 5.5 degrees.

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
- Half field: 5.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.67472 | 1.726 | 1.525 / 56.2 | element 1, asphere |
| 2 | -1.95241 | 0.5 | 1.586 / 29.9 | element 2 |
| 3 | -6.13108 | 0.68 | air | asphere |
| 4 | -1.19695 | 0.5 | 1.586 / 29.9 | element 3, asphere |
| 5 | -1.85871 | 0.358 | air | asphere |
| 6 | 2.94676 | 1.602 | 1.525 / 56.2 | element 4, asphere |
| 7 | 2.39554 | 0.49 | air | asphere |
| 8 | infinity | 0.16 | 1.517 / 64.2 |  |
| 9 | infinity | 0.884 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.14216 | -1.2089E-02 | 2.7648E-02 | -8.1647E-02 | 2.765E-02 | 3.4848E-02 | -1.8828E-02 | -4.0905E-02 |
| 3 | 15.00753 | 3.7908E-02 | -6.7878E-02 | 1.1743E-02 | 1.3739E-02 | -5.7311E-03 | -1.4851E-02 | -6.7008E-03 |
| 4 | -0.35222 | 7.3512E-02 | -3.3802E-02 | -2.0897E-03 | 8.0265E-03 | -1.9788E-03 | -1.2087E-02 | -3.7764E-03 |
| 5 | -0.63013 | 2.9468E-02 | -4.1733E-02 | -1.8359E-02 | 1.45E-02 | 1.1265E-02 | 3.6633E-03 | 5.3822E-04 |
| 6 | -6.17316 | 5.0574E-02 | -1.5384E-01 | 3.8851E-02 | 1.8549E-02 | -8.4243E-04 | -3.0233E-03 | -9.1872E-04 |
| 7 | -0.97556 | 9.7678E-03 | -6.5119E-02 | 3.1257E-03 | 6.027E-03 | 1.0456E-03 | -5.0459E-04 | -2.244E-04 |

| surface | A10 |
|---|---|
| 1 | 2.5779E-02 |
| 3 | 9.5792E-03 |
| 4 | 1.72E-02 |
| 5 | -1.5887E-03 |
| 6 | 3.9158E-04 |
| 7 | 5.4202E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
