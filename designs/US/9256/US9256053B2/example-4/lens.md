# Miniature camera lens, 5 elements, 4.215 mm

- lens: US9256053B2/example-4
- source: US9256053B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.215
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.215
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21421 | 0.62 | 1.5434 / 56.04 | element 1, asphere |
| 2 | -11.96651 | 0.023 | air | asphere |
| 3 | -13.64142 | 0.2 | 1.63551 / 23.9 | element 2, asphere |
| 4 | 3.78316 | 0.061 | air | asphere |
| 5 | infinity | 0.337 | air | stop |
| 6 | -2.70776 | 0.594 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -3.10284 | 0.442 | air | asphere |
| 8 | -1.5661 | 0.43 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.43951 | 0.656 | air | asphere |
| 10 | -8.72121 | 0.251 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.39998 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.7250428 | 3.2844826E-01 | -2.1022251E-01 | 1.7605834E-01 | 2.5083093E-03 | -4.122085E-02 | -1.3731968E-02 |
| 2 | -10.9999999 | 1.1322691E-01 | -1.2080116E-01 | 1.9576856E-01 | -2.1763299E-01 | 5.5039962E-02 | 7.3490306E-02 |
| 3 | 9.000009 | 9.5329921E-02 | 8.1139742E-03 | 1.6872933E-01 | -7.163738E-01 | 1.1173509E+00 | -4.6378883E-01 |
| 4 | 8.3302426 | 3.8726567E-02 | 7.5345456E-02 | 1.2011422E-01 | -2.2857969E-01 | 4.8785031E-01 | 3.7935423E-02 |
| 6 | -9.1423779 | -6.0564327E-02 | -3.4733417E-01 | 9.9946226E-01 | -1.1633335E+00 | 2.0902204E-01 | 0 |
| 7 | 6.73074 | 7.8602641E-02 | -5.822109E-02 | 1.4678758E-01 | -4.5350062E-02 | 9.9110921E-03 | 0 |
| 8 | -6.0620981 | -3.2823569E-02 | 1.2761805E-02 | -1.9613557E-01 | 2.1482833E-01 | -1.120921E-01 | 1.8009003E-02 |
| 9 | -6.0100235 | 4.3426677E-03 | 2.1566569E-02 | -7.0092625E-02 | 4.200429E-02 | -1.0747341E-02 | 2.6013084E-04 |
| 10 | -11.000009 | 2.9225028E-03 | -4.1772951E-02 | 3.309462E-02 | -1.1672417E-02 | 1.8700662E-03 | -1.1042574E-04 |
| 11 | -11.000009 | -7.4997924E-02 | 3.4795594E-02 | -1.4653071E-02 | 4.0586241E-03 | -6.5064959E-04 | 4.1316759E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.215 | mm | 0.0169 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
