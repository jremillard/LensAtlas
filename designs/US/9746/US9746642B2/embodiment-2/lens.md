# Miniature camera lens, 5 elements, 4.1 mm

- lens: US9746642B2/embodiment-2
- source: US9746642B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lenses and
photographing apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 4.1 mm.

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
| 1 | infinity | -0.21 | air | stop |
| 2 | 1.8085 | 0.7666 | 1.5441 / 56 | element 1, asphere |
| 3 | -6.1795 | 0.0955 | air | asphere |
| 4 | infinity | 0.28 | 1.6416 / 23.1 | element 2 |
| 5 | 2.6727 | 0.341 | air | asphere |
| 6 | -10.0181 | 0.5092 | 1.5441 / 56 | element 3, asphere |
| 7 | -2.9808 | 0.1575 | air | asphere |
| 8 | -2.0563 | 0.4 | 1.6416 / 23.1 | element 4, asphere |
| 9 | -2.2614 | 0.5007 | air | asphere |
| 10 | 2.281 | 0.6898 | 1.5348 / 56 | element 5, asphere |
| 11 | 1.3667 | 0.2696 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64 |  |
| 13 | infinity | 0.6878 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.20315 | -9.5962E-03 | 2.5612E-02 | -9.601E-02 | 1.2328E-01 | -9.3204E-02 | 2.1965E-02 |
| 3 | -56.074 | 2.9209E-03 | -4.4636E-02 | -2.9317E-02 | 1.0071E-01 | -1.2323E-01 | 4.7504E-02 |
| 5 | -19.017 | 6.1862E-02 | -1.8169E-02 | 6.3174E-03 | 3.6842E-02 | -2.2048E-02 | -8.2438E-03 |
| 6 | 104.52 | -9.9797E-02 | 1.1186E-02 | 9.7518E-02 | -1.1215E-01 | 1.097E-01 | -3.6851E-02 |
| 7 | -47.499 | -1.304E-01 | 3.6126E-02 | 6.0222E-02 | -7.4471E-02 | 4.3033E-02 | -8.8532E-03 |
| 8 | -20.48 | 8.7344E-03 | -6.094E-02 | 5.7502E-02 | -1.4889E-02 | -1.5116E-02 | 6.07E-03 |
| 9 | 1.2381 | 1.154E-01 | -8.2993E-02 | 5.323E-02 | -4.1508E-03 | -8.7576E-03 | 3.0761E-03 |
| 10 | -10.311 | -1.153E-01 | 1.0341E-02 | 5.7125E-03 | -7.2556E-04 | -9.8304E-05 | 1.4873E-05 |
| 11 | -4.1487 | -8.3146E-02 | 2.4856E-02 | -6.0823E-03 | 9.1557E-04 | -8.0681E-05 | 3.6922E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
