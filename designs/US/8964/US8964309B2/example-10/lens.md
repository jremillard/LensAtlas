# Miniature camera lens, 5 elements, 3.68 mm

- lens: US8964309B2/example-10
- source: US8964309B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.68 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air |  |
| 2 | 1.658 | 0.49 | 1.53048 / 55.71 | element 1, asphere |
| 3 | -10.001 | 0.08 | air | asphere |
| 4 | infinity | 0.3 | 1.63415 / 23.96 | element 2, asphere |
| 5 | 2.509 | 0.27 | air | asphere |
| 6 | 2.878 | 0.38 | 1.53048 / 55.71 | element 3, asphere |
| 7 | 10.768 | 0.55 | air | asphere |
| 8 | -3.464 | 0.48 | 1.53048 / 55.71 | element 4, asphere |
| 9 | -1.197 | 0.48 | air | asphere |
| 10 | -4 | 0.3 | 1.53048 / 55.71 | element 5, asphere |
| 11 | 1.25 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.604 | -7.64923E-03 | -6.61202E-02 | -3.82529E-02 | 3.62983E-03 | -3.02117E-02 | -2.26503E-06 |
| 3 | -19.882 | -9.76822E-02 | 1.66073E-01 | -1.97831E-01 | 7.57434E-02 | -3.02117E-02 | -2.26503E-06 |
| 4 | -19.882 | -8.85508E-02 | 4.22964E-01 | -3.59857E-01 | 1.48005E-01 | -3.02117E-02 | -2.26503E-06 |
| 5 | -19.882 | 8.01115E-02 | 1.722E-01 | -1.83215E-01 | 1.29753E-01 | -3.02117E-02 | -2.26503E-06 |
| 6 | -31.766 | 3.06089E-02 | -8.6184E-02 | 1.24178E-01 | -5.67157E-02 | 1.18947E-02 | -2.26503E-06 |
| 7 | 36.593 | -8.35223E-02 | 4.26093E-02 | -6.92873E-02 | 5.44965E-02 | -4.09131E-03 | -2.26503E-06 |
| 8 | -6.269 | -2.2914E-02 | -5.16946E-02 | 3.35788E-02 | -1.97439E-02 | -4.94338E-03 | -2.26503E-06 |
| 9 | -6.269 | -9.67204E-02 | 7.41646E-02 | -2.22276E-02 | 3.9206E-03 | -5.56978E-04 | -2.26503E-06 |
| 10 | 0.264 | -7.70196E-02 | 2.3565E-02 | 3.70749E-04 | -7.9011E-04 | 8.71061E-05 | -2.26503E-06 |
| 11 | -8.819 | -7.18921E-02 | 2.68757E-02 | -8.85859E-03 | 1.76551E-03 | -2.03412E-04 | 9.98685E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
