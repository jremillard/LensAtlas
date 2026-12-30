# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-3
- source: US7345830B2
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 1 mm.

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
| 1 | 0.5371 | 0.16244 | 1.469689 / 78 | element 1, asphere |
| 2 | -1.8316 | 0.01722 | air | asphere |
| 3 | infinity | 0.24136 | air | stop |
| 4 | -0.3687 | 0.12928 | 1.608166 / 28 | element 2, asphere |
| 5 | -0.9144 | 0.01722 | air | asphere |
| 6 | 0.424 | 0.17937 | 1.51081 / 56 | element 3, asphere |
| 7 | 0.4216 | 0.0501 | air | asphere |
| 8 | 0.2767 | 0.14684 | 1.51081 / 56 | element 4, asphere |
| 9 | 0.3235 | 0.12054 | air | asphere |
| 10 | infinity | 0.06888 | 1.518249 / 64.1 |  |
| 11 | infinity | 0.12192 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.213 | -0.5704 | 4.783 | -62.39 | 67.55 | 549.2 | 0.03605 | -19190 | 34920 |
| 2 | 0 | -0.235 | 2.235 | -45.84 | 14.55 | 1253 | -814 | -43650 | -129800 |
| 4 | 0.677 | 1.047 | -3.782 | 55.16 | 23.83 | -778.5 | -1080 | 26640 | -50280 |
| 5 | 0.021 | -0.05821 | -18.62 | 94.19 | -15.08 | -620.7 | -103.3 | 8253 | -12460 |
| 6 | -6.977 | -1.913 | 4.037 | 2.363 | -6.904 | -139.3 | 19.33 | 1637 | -3258 |
| 7 | -0.3748 | -1.61 | -7.983 | 12.64 | 20.97 | -109.6 | -26.04 | 369 | -445.2 |
| 8 | -8.366 | 2.543 | -8.566 | -24.27 | 2.259 | 79.81 | 119.8 | 47.33 | -473.2 |
| 9 | -5.193 | 1.798 | -11.46 | 10.6 | -12.95 | -8.499 | 72.31 | 106.7 | -258.6 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The K of the patent is 1 + K of this file: K = 1 means a sphere there, and rays come together only
  this way.
- A5 of surface 5 is printed as 9.419 x 10^2. With it the rays scatter over 0.1 mm at half field
  (focal length 1 mm), with 9.419 x 10 they meet within 0.005 mm. The other examples have 39 to 114.
  The smaller value is entered. A8 of surface 1 is printed as 3.605 x 10^-2, where the other
  examples have 200 to 770; it may be 3.605 x 10^2, but the rays do not decide it.
