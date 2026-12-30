# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-9
- source: US7206143B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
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
imaging system incorporating the same". It has 4 elements and 8 aspheric surfaces. The focal length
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
| 2 | 4.6785 | 1.2146 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -1.8093 | 0.3661 | air | asphere |
| 4 | -1.2152 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | -16.4106 | 0.2 | air | asphere |
| 6 | 12.9431 | 0.85 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -3.641 | 0.6191 | air | asphere |
| 8 | 1.6611 | 0.8002 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.479 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -34.3369 | 5.6088E-03 | -2.6842E-02 | -1.7679E-02 | 0 |
| 3 | 0 | -1.5983E-02 | -4.1736E-03 | -4.6832E-03 | 0 |
| 4 | -1.0931 | 4.1808E-02 | -2.4778E-02 | 1.3685E-02 | 0 |
| 5 | 0 | 2.0876E-02 | -1.7603E-02 | 3.3464E-03 | 0 |
| 6 | 0 | 1.3357E-02 | -1.6133E-03 | -8.3914E-04 | 0 |
| 7 | -1.8196 | -4.1349E-03 | 2.014E-02 | -3.1065E-03 | 0 |
| 8 | -3.1182 | -1.4085E-02 | -2.359E-03 | 8.4456E-04 | -5.4657E-05 |
| 9 | -2.2781 | -2.4102E-02 | 1.5211E-03 | 1.6645E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
