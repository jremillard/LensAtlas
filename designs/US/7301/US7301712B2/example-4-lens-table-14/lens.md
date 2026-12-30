# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-4-lens-table-14
- source: US7301712B2
- example: Example 4 lens table 14, in text.md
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
| 2 | -8.9282 | 1.4402 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7917 | 0.2808 | air | asphere |
| 4 | -5.1048 | 0.6 | 1.70514 / 41.2 | element 2, asphere |
| 5 | 1.1356 | 0.4673 | air | asphere |
| 6 | 10.6525 | 1.2427 | 1.65156 / 56.2 | element 3, asphere |
| 7 | -2.0845 | 0.75 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.4096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.7037 | -1.319E-01 | 1.2073E-01 | -5.7355E-01 | 4.7588E-01 |
| 3 | -2.7037 | -1.1923E-01 | -1.1957E-02 | 1.2911E-02 | -1.1746E-02 |
| 4 | 11.3677 | 4.287E-02 | -5.1596E-02 | 2.6728E-02 | -5.2315E-04 |
| 5 | -8.2739 | -1.2967E-02 | 2.5993E-02 | -1.7965E-02 | 3.9816E-03 |
| 6 | -1.0468 | -1.4779E-01 | 1.2039E-01 | -3.6583E-02 | 2.6587E-03 |
| 7 | -1.0468 | -1.7573E-02 | -1.1577E-02 | 1.1866E-02 | -2.3216E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 4 lens table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
