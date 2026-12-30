# Miniature camera lens, 5 elements, 2.02 mm

- lens: US12399348B2/example-6
- source: US12399348B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.02 mm.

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
| 1 | infinity | 0.014 | air | 0 in the patent, stop |
| 2 | 7.4724 | 0.37 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -20.3821 | 0.0929 | air | 2 in the patent, asphere |
| 4 | 5.3472 | 0.22 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -4.4514 | 0.02 | air | 4 in the patent, asphere |
| 6 | 1.4054 | 0.22 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 1.0945 | 0.2796 | air | 6 in the patent, asphere |
| 8 | -1.961 | 0.87 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -0.5874 | 0.02 | air | 8 in the patent, asphere |
| 10 | 1.17 | 0.3362 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 0.5146 | 0.5621 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3201 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -93.1121 | -2.8904E-01 | -4.4901E-01 | -8.5335E-01 | 0 | 0 | 0 | 0 |
| 3 | 15.2584 | -6.0827E-01 | -6.1879E+00 | 3.6238E+01 | -1.3444E+02 | 2.9808E+02 | -2.6757E+02 | 0 |
| 4 | -88.8751 | 7.733E-01 | -9.2915E+00 | 3.4858E+01 | -1.7485E+02 | 8.8433E+02 | -3.175E+03 | 7.403E+03 |
| 5 | 18.4831 | 1.2842E+00 | -4.8828E+00 | 2.5233E+00 | 4.538E+01 | -2.2841E+02 | 5.7289E+02 | -8.9045E+02 |
| 6 | -4.175 | -5.9668E-01 | 3.7938E-01 | -1.1803E+00 | 1.8597E+01 | -7.4162E+01 | 1.2739E+02 | -1.2178E+02 |
| 7 | -7.0648 | -3.7506E-01 | 8.76E-01 | -3.1807E+00 | 1.0209E+01 | -1.705E+01 | 6.9388E+00 | 1.6477E+01 |
| 8 | 2.1991 | 3.2754E-01 | 1.1116E-01 | -2.148E+00 | 8.6864E+00 | -1.9051E+01 | 2.6371E+01 | -2.3194E+01 |
| 9 | -2.2799 | 2.1394E-01 | -2.1122E+00 | 7.6183E+00 | -1.8004E+01 | 2.852E+01 | -2.9527E+01 | 1.9162E+01 |
| 10 | -0.9812 | -4.9607E-01 | 4.7131E-01 | -5.6712E-01 | 5.5573E-01 | -3.7986E-01 | 1.727E-01 | -5.0185E-02 |
| 11 | -3.9158 | -1.2791E-01 | 3.8482E-02 | 5.5971E-03 | -1.9139E-02 | 1.4684E-02 | -6.5545E-03 | 1.7622E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | -9.6689E+03 | 5.2245E+03 |
| 5 | 8.5247E+02 | -3.7334E+02 |
| 6 | 8.3177E+01 | -3.3925E+01 |
| 7 | -2.2332E+01 | 8.3082E+00 |
| 8 | 1.1872E+01 | -2.6905E+00 |
| 9 | -7.0252E+00 | 1.1009E+00 |
| 10 | 8.5256E-03 | -6.4564E-04 |
| 11 | -2.6277E-04 | 1.6652E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.046 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.986 mm and the patent prints 2.02. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
