# Miniature camera lens, 4 elements, 4.078 mm, f/4.01

- lens: US7035023B2/example-23
- source: US7035023B2
- example: Example 23, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.078
- f_number: 4.01
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 4 elements
and 8 aspheric surfaces. The focal length is 4.078 mm at f/4.01, with a half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.996 | 1 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -1.641 | 0.44 | air | asphere |
| 4 | -0.677 | 0.7 | 1.58306 / 30.2 | element 2, asphere |
| 5 | -2.506 | 0.1 | air | asphere |
| 6 | 1.882 | 1.26 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -3.332 | 0.48 | air | asphere |
| 8 | -1.354 | 0.72 | 1.58306 / 30.2 | element 4, asphere |
| 9 | -2.31 | 1.22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -12.3624 | 0 | -1.30462E-01 | 1.1607E-01 | -2.61064E-01 |
| 3 | -0.366568 | -1.21079E-01 | -2.80057E-02 | 9.28937E-02 | -8.80623E-02 |
| 4 | -2.20647 | -3.14623E-01 | 4.69745E-01 | -9.55122E-02 | -7.82209E-02 |
| 5 | 1.68609 | -3.42262E-02 | 1.0881E-01 | -1.05214E-02 | 1.72397E-03 |
| 6 | -10.6364 | -2.61412E-02 | 4.33284E-03 | -1.13261E-02 | 4.12931E-03 |
| 7 | 0.541556 | 5.2564E-02 | -2.04724E-02 | 2.40962E-03 | -2.46846E-04 |
| 8 | -0.703483 | 3.52387E-02 | 2.08498E-02 | -6.08099E-03 | 3.40941E-04 |
| 9 | -0.868417 | 5.87767E-03 | 4.83556E-03 | -1.0473E-03 | 5.4789E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.078 | mm | 0.0163 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
