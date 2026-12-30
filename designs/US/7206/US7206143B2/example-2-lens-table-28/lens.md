# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-2-lens-table-28
- source: US7206143B2
- example: Example 2 lens table 28, in text.md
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
| 2 | 3.0843 | 0.8564 | 1.60311 / 60.64 | element 1 |
| 3 | -10.6426 | 0.3922 | air |  |
| 4 | -3.3263 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 4.6349 | 0.2 | air | asphere |
| 6 | -46.2321 | 1.0375 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.2089 | 0.2 | air | asphere |
| 8 | 1.7661 | 0.8 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.5032 | 1.5351 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 4.6395 | -0.030854 | 0.053138 | -0.026513 | 0.0090609 |
| 5 | -62.6728 | 0.018267 | -0.017899 | 0.0031652 |  |
| 6 | 771.1171 | 0.057657 | -0.030982 | 0.0066834 |  |
| 7 | -1.0467 | 0.022897 | -0.0047964 | 0.0029245 | 0.00016877 |
| 8 | -2.821 | -0.021878 | -0.0029258 | 0.0011735 | -7.1091e-05 |
| 9 | -2.5376 | -0.036646 | 0.00501 | -0.00065295 | 5.2524e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 2 lens table 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
