# Miniature camera lens, 2 elements, 3.8 mm

- lens: US7525741B1/embodiment-5
- source: US7525741B1
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Two-piece optical lens system
for taking image". It has 2 elements and 4 aspheric surfaces. The focal length is 3.8 mm.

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
| 1 | infinity | 0 | air | 0 in the patent, stop |
| 2 | 1.211 | 0.5 | 1.5434 / 56.5 | 1 in the patent, element 1, asphere |
| 3 | 4.5326 | 0.976 | air | 2 in the patent, asphere |
| 4 | -3.5189 | 1.265 | 1.6073 / 26.6 | 3 in the patent, element 2, asphere |
| 5 | -31.3702 | 0.46 | air | 4 in the patent, asphere |
| 6 | infinity | 0.3 | 1.5168 / 64.2 | 5 in the patent |
| 7 | infinity | 0.492 | air | 6 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.358145 | -2.54403E-02 | -2.89336E-01 | 2.20118E+00 | -1.01746E+01 | 2.37981E+01 |
| 3 | -44.4131 | 1.13437E-02 | 6.5931E-01 | -5.61432E+00 | 1.60916E+01 | -1.16886E+00 |
| 4 | 0.871123 | -1.60232E-01 | -8.58893E-01 | 1.79418E+00 | 7.37499E+00 | -5.73676E+01 |
| 5 | 0.852248 | -4.81666E-02 | -1.12689E-02 | 8.69445E-03 | -1.53795E-02 | 1.22324E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
