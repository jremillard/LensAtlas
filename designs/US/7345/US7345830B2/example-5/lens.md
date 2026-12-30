# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-5
- source: US7345830B2
- example: Example 5, in text.md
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
- Stop: 0.03598 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3539 | 0.2144 | 1.472819 / 77.6 | 2 in the patent, element 1, asphere |
| 2 | 5.0596 | 0.17418 | air | 3 in the patent, asphere |
| 3 | -0.389 | 0.13492 | 1.608166 / 27.2 | 4 in the patent, element 2, asphere |
| 4 | -1.1267 | 0.01799 | air | 5 in the patent, asphere |
| 5 | 1.0634 | 0.15986 | 1.512221 / 56.2 | 6 in the patent, element 3, asphere |
| 6 | 1.7431 | 0.02873 | air | 7 in the patent, asphere |
| 7 | 0.2988 | 0.15354 | 1.512221 / 56.2 | 8 in the patent, element 4, asphere |
| 8 | 0.2761 | 0.12592 | air | 9 in the patent, asphere |
| 9 | infinity | 0.05397 | 1.518249 / 64.1 | 10 in the patent |
| 10 | infinity | 0.11244 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.153 | -0.5606 | 4.206 | -48.96 | 3.602 | 231.2 | 706.7 | -6655 | -18890 |
| 2 | 39.18 | -0.04565 | -2.447 | -5.303 | 3.506 | 207.5 | -890 | -21640 | 58960 |
| 3 | 1.105 | -1.237 | -4.509 | 48.57 | -231.5 | -840.1 | 5243 | 43130 | -238500 |
| 4 | 2.382 | -3.536 | -13.46 | 104.5 | 32.72 | -665.8 | -972.8 | 3735 | 5179 |
| 5 | -222.1 | -2.391 | 12.05 | 4.96 | -52.83 | -216.1 | 113.8 | 2322 | -3828 |
| 6 | -0.0669 | 0.1034 | -0.4373 | -3.41 | -1.294 | -20.37 | -24.55 | 261 | -395.8 |
| 7 | -8.617 | 2.285 | -11.99 | -5.598 | 12.73 | 62.17 | -50.38 | -48.03 | 48.45 |
| 8 | -3.707 | 0.07338 | -7.828 | 15.66 | -18.49 | -20.64 | 63.25 | 57.78 | -13.31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.5 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The K of the patent is 1 + K of this file: K = 1 means a sphere there, and rays come together only
  this way.
