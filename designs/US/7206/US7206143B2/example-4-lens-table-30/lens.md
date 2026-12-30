# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4-lens-table-30
- source: US7206143B2
- example: Example 4 lens table 30, in text.md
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
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8944 | 0.7253 | 1.52542 / 55.7 | element 1, asphere |
| 2 | -4.0192 | 0.05 | air |  |
| 3 | infinity | 0.15 | air | stop |
| 4 | 98.0982 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 2.6299 | 0.7592 | air |  |
| 6 | -10.9088 | 1.033 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -3.0597 | 0.2 | air | asphere |
| 8 | 1.7442 | 0.9 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.4835 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.7442 | -1.7837E-02 | -5.6534E-03 | -2.954E-04 | 0 |
| 4 | 0 | 7.4894E-03 | 2.9077E-02 | -1.6418E-02 | 0 |
| 6 | -572.4727 | 2.5527E-02 | -8.4825E-03 | 1.3034E-03 | 0 |
| 7 | -1.8546 | -2.7323E-03 | 2.4305E-03 | -3.0941E-04 | 0 |
| 8 | -3.5723 | -6.7489E-03 | -2.0623E-03 | 6.1861E-04 | -3.8329E-05 |
| 9 | -2.5764 | -1.2584E-02 | 4.63E-04 | 7.13E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 4 lens table 30 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
