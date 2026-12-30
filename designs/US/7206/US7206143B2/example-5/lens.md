# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-5
- source: US7206143B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 3.6303 | 1.0301 | 1.52542 / 55.7 | element 1, asphere |
| 3 | -2.4866 | 0.2596 | air |  |
| 4 | -1.5146 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | -68.8423 | 0.2 | air |  |
| 6 | 86.4611 | 0.85 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.8323 | 0.2 | air | asphere |
| 8 | 1.8538 | 0.8686 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.5592 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.6417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.5872 | -0.015169 | 0.0028143 | -0.014063 |  |
| 4 | 0 | 0.094079 | 0.0040581 | 0.012 |  |
| 6 | 0 | 0.023924 | -0.0038788 | -0.00055994 |  |
| 7 | -3.0771 | 0.0061182 | 0.015248 | -0.0021155 |  |
| 8 | -3.2033 | -0.021148 | -0.0028724 | 0.0014865 | -0.00013246 |
| 9 | -2.1411 | -0.037778 | 0.0046337 | -0.00022796 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
