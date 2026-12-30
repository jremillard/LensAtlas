# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-5
- source: US7301712B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm.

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
| 1 | infinity | 0.15 | air | stop |
| 2 | -3.5483 | 0.9441 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7869 | 0.1 | air | asphere |
| 4 | 5.1411 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8668 | 0.5579 | air | asphere |
| 6 | 2.7069 | 0.731 | 1.52542 / 55.78 | element 3, asphere |
| 7 | 40.9062 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.5575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.8164 | -2.0149E-01 | 1.6121E-01 | -7.0842E-01 | 4.7295E-01 |
| 3 | -3.2085 | -1.9378E-01 | -1.2206E-02 | 8.1481E-02 | -1.0139E-01 |
| 4 | 0 | 5.3097E-02 | 2.9052E-02 | -1.8627E-02 | 1.7525E-03 |
| 5 | -5.2416 | 3.9126E-02 | 3.2573E-02 | 2.9813E-03 | -7.929E-03 |
| 6 | 0 | -8.4473E-02 | 3.2379E-02 | -1.0481E-02 | 2.9594E-04 |
| 7 | 0 | 1.3909E-02 | -9.6102E-03 | 1.8961E-03 | -9.808E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
