# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4
- source: US7206143B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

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
| 2 | 2.7742 | 0.8625 | 1.60311 / 60.64 | element 1 |
| 3 | -17.906 | 0.3632 | air |  |
| 4 | -3.9643 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 4.2871 | 0.2022 | air | asphere |
| 6 | 22.7387 | 1.0168 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.9109 | 0.2 | air | asphere |
| 8 | 1.8904 | 1 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.5825 | 1.5109 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 8.1966 | -3.1174E-02 | 6.2154E-02 | -3.6541E-02 | 1.6101E-02 |
| 5 | -57.0316 | 5.598E-02 | -4.6238E-02 | 1.2293E-02 | 0 |
| 6 | 0 | 9.1922E-02 | -5.0945E-02 | 9.6274E-03 | 0 |
| 7 | -0.3738 | 2.5736E-02 | 3.5168E-03 | -5.6535E-04 | 3.378E-04 |
| 8 | -3.0464 | -3.1383E-02 | -1.0264E-03 | 1.4742E-03 | -1.2517E-04 |
| 9 | -2.1898 | -4.5943E-02 | 8.4927E-03 | -1.0401E-03 | 6.3153E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
