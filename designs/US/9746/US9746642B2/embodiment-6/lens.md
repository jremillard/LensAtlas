# Miniature camera lens, 5 elements, 3.62 mm

- lens: US9746642B2/embodiment-6
- source: US9746642B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 3.62 mm.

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
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.7047 | 0.5851 | 1.5441 / 56 | element 1, asphere |
| 3 | -5.9921 | 0.0694 | air | asphere |
| 4 | infinity | 0.22 | 1.6504 / 21.5 | element 2 |
| 5 | 3.2857 | 0.2951 | air | asphere |
| 6 | -5.2722 | 0.3728 | 1.5441 / 56 | element 3, asphere |
| 7 | -2.1553 | 0.2042 | air | asphere |
| 8 | -1.2306 | 0.3506 | 1.6504 / 21.5 | element 4, asphere |
| 9 | -1.6385 | 0.4503 | air | asphere |
| 10 | 1.8932 | 0.8307 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.246 | 0.2918 | air | asphere |
| 12 | infinity | 0.11 | 1.5168 / 64 |  |
| 13 | infinity | 0.6635 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.4723 | -1.6271E-02 | 2.3711E-02 | -1.8778E-01 | 1.7245E-01 | -2.0206E-02 | -1.3483E-01 |
| 3 | -50.528 | -1.8833E-02 | -8.597E-02 | -2.5697E-02 | 1.8321E-02 | -4.9731E-02 | 4.7504E-02 |
| 5 | -29.811 | 1.9374E-02 | -2.9766E-02 | 7.7593E-03 | 7.4576E-02 | -8.3451E-02 | -8.2438E-03 |
| 6 | 34.477 | -1.2616E-01 | -1.3662E-01 | 2.3398E-01 | 1.0879E-01 | 8.5921E-02 | -3.6852E-02 |
| 7 | -30.072 | -1.7594E-01 | -1.6635E-03 | 4.6754E-02 | -1.6886E-02 | 1.0684E-01 | -1.2166E-02 |
| 8 | -8.8694 | -8.4934E-03 | -9.3761E-02 | 2.1384E-02 | -8.24E-03 | 2.9535E-03 | -2.1143E-02 |
| 9 | 0.55726 | 1.5202E-01 | -7.7547E-02 | 6.0668E-02 | -9.6938E-03 | -1.1402E-02 | 9.353E-03 |
| 10 | -13.869 | -1.1475E-01 | 1.5715E-02 | 5.2165E-03 | -9.1413E-04 | -1.0545E-04 | 2.0735E-05 |
| 11 | -5.5851 | -6.1531E-02 | 1.7717E-02 | -4.8126E-03 | 8.7227E-04 | -9.7381E-05 | 5.0425E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
