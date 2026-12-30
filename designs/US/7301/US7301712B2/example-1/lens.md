# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-1
- source: US7301712B2
- example: Example 1, in text.md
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
| 2 | -6.5436 | 1.0517 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7168 | 0.1 | air | asphere |
| 4 | -30.012 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.7919 | 0.5843 | air | asphere |
| 6 | 3.999 | 1.2677 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -2.9858 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.3868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 16.6569 | -2.1175E-01 | 2.4986E-01 | -1.0799E+00 | 6.7759E-01 |
| 3 | -3.0582 | -2.0333E-01 | -1.0575E-02 | 3.6568E-02 | -7.242E-02 |
| 4 | 0 | 2.1456E-02 | -4.1265E-02 | 3.3083E-02 | -3.5946E-03 |
| 5 | -5.0261 | 1.4181E-02 | 1.8308E-02 | -2.1621E-02 | 7.4684E-03 |
| 6 | 0 | -7.3992E-02 | 5.0526E-02 | -1.0842E-02 | -5.795E-04 |
| 7 | -6.1449 | -1.2884E-02 | -1.7773E-02 | 1.5345E-02 | -3.1206E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
