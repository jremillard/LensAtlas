# Miniature camera lens, 5 elements, 2.21 mm

- lens: US12078784B2/example-4
- source: US12078784B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.184 | 0.3289 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.2863 | 0.8611 | air | asphere |
| 3 | infinity | 0.0794 | air | stop in the patent, stop |
| 4 | 4.2238 | 0.6103 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -2.298 | 0.2601 | air | 4 in the patent, asphere |
| 6 | 197.5863 | 0.2684 | 1.67 / 20.3 | 5 in the patent, element 3, asphere |
| 7 | -99 | 0.3064 | air | 6 in the patent, asphere |
| 8 | -2.3501 | 0.9086 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -0.9209 | 0.028 | air | 8 in the patent, asphere |
| 10 | 1.6228 | 0.5293 | 1.67 / 20.3 | 9 in the patent, element 5, asphere |
| 11 | 0.7388 | 0.7112 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3594 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -52.9162 | 2.6002E-01 | -2.6004E-01 | 3.4196E-01 | -4.0057E-01 | 3.7133E-01 | -2.4584E-01 | 1.0653E-01 |
| 2 | -36.9066 | 3.7089E-01 | -3.3734E-01 | 8.225E-01 | -1.9374E+00 | 3.8619E+00 | -5.1504E+00 | 4.2215E+00 |
| 4 | -60.4636 | 4.1879E-02 | -3.4083E-01 | 2.498E+00 | -2.9064E+01 | 1.9633E+02 | -7.9694E+02 | 1.8958E+03 |
| 5 | 0 | -1.6602E-01 | -1.6797E-01 | 9.1586E-01 | -2.7011E+00 | -1.0961E+00 | 2.6277E+01 | -7.0188E+01 |
| 6 | -99 | -2.5978E-01 | -1.86E-01 | -6.4436E-02 | 3.4619E+00 | -1.4607E+01 | 3.2167E+01 | -3.9495E+01 |
| 7 | -99 | -3.9646E-02 | -5.627E-01 | 1.9217E+00 | -3.9966E+00 | 5.5619E+00 | -4.8456E+00 | 2.3939E+00 |
| 8 | -7.6897 | 1.9233E-01 | -6.8453E-01 | 1.6705E+00 | -2.5444E+00 | 2.5269E+00 | -1.6376E+00 | 6.6191E-01 |
| 9 | -0.9708 | 1.8141E-01 | -3.2465E-01 | 5.5882E-01 | -6.8116E-01 | 5.9805E-01 | -3.5764E-01 | 1.3311E-01 |
| 10 | -2.9867 | -2.9123E-01 | 4.6572E-02 | 1.6437E-01 | -2.5686E-01 | 1.8973E-01 | -8.2879E-02 | 2.0687E-02 |
| 11 | -3.2862 | -1.9733E-01 | 1.651E-01 | -1.0732E-01 | 5.0308E-02 | -1.6711E-02 | 3.8166E-03 | -5.6857E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.6821E-02 | 2.9386E-03 |
| 2 | -1.8539E+00 | 3.1601E-01 |
| 4 | -2.4524E+03 | 1.3196E+03 |
| 5 | 8.0142E+01 | -3.5522E+01 |
| 6 | 2.5027E+01 | -6.2936E+00 |
| 7 | -5.628E-01 | 3.7549E-02 |
| 8 | -1.4961E-01 | 1.4196E-02 |
| 9 | -2.642E-02 | 1.9649E-03 |
| 10 | -2.2236E-03 | -7.0476E-06 |
| 11 | 4.9697E-05 | -1.9326E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.18885). The
  patent means something else, or the number was misread.
