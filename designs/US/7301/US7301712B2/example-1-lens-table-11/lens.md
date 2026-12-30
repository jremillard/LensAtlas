# Miniature camera lens, 3 elements, 3.73 mm

- lens: US7301712B2/example-1-lens-table-11
- source: US7301712B2
- example: Example 1 lens table 11, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.73 mm.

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
| 1 | infinity | 0.1696 | air | stop |
| 2 | -11.0541 | 1.1212 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.8354 | 0.1144 | air | asphere |
| 4 | -20.1658 | 0.6782 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8891 | 0.5892 | air | asphere |
| 6 | 3.2644 | 1.1603 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -4.4171 | 0.3 | air | asphere |
| 8 | infinity | 2 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.2469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 20.6298 | -1.4605E-01 | 8.1598E-02 | -4.1554E-01 | 2.6589E-01 |
| 3 | -3.0962 | -1.4289E-01 | -1.4452E-02 | 3.5563E-02 | -3.3357E-02 |
| 4 | 0 | -3.8125E-03 | 1.7604E-02 | 2.0635E-02 | -1.2278E-02 |
| 5 | -4.8586 | 4.7243E-03 | 1.4633E-02 | 5.7255E-03 | -4.4597E-03 |
| 6 | 0 | -5.0546E-02 | 2.1779E-02 | -6.0043E-03 | 3.638E-04 |
| 7 | -27.4772 | -1.773E-02 | 5.1424E-03 | -2.5695E-04 | -4.1667E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Example 1 lens table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
