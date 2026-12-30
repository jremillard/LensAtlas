# Miniature camera lens, 6 elements, 4.101 mm, f/1.75

- lens: US11372212B2/embodiment-1
- source: US11372212B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.101
- f_number: 1.75
- half_field_deg: 44.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.101 mm at f/1.75, with a half field of 44.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.39 | 0.309 | 1.5467 / 55.82 | element 1, asphere |
| 2 | -7.881 | 0.028 | air | asphere |
| 3 | 2.662 | 0.41 | 1.6781 / 19.39 | element 2, asphere |
| 4 | 2.027 | 0.227 | air | asphere |
| 5 | 70.64 | 0.612 | 1.5467 / 55.82 | element 3, asphere |
| 6 | -4.274 | 0.571 | air | asphere |
| 7 | 3.507 | 0.26 | 1.6516 / 22.54 | element 4, asphere |
| 8 | 2.445 | 0.274 | air | asphere |
| 9 | 7.907 | 0.841 | 1.5467 / 55.82 | element 5, asphere |
| 10 | -2.477 | 0.612 | air | asphere |
| 11 | 3.95 | 0.426 | 1.5461 / 56.03 | element 6, asphere |
| 12 | 1.176 | 0.637 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.228 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.388 | 0.1558 | -0.23458 | -0.7921 | 4.0064 | -6.4565 | 4.4246 | -0.7108 | 1.2993 | -1.677 |
| 2 | -198.08 | -0.052184 | 0.42569 | -2.3991 | 8.0236 | -16.172 | 21.371 | -17.156 | 6.9744 | -0.83133 |
| 3 | 3.1684 | -0.27739 | 0.26003 | -2.4146 | 9.3548 | -21.598 | 31.294 | -27.803 | 13.562 | -2.7845 |
| 4 | 1.3381 | -0.2349 | 0.085339 | -1.0726 | 4.1307 | -9.3561 | 12.569 | -9.7204 | 3.9983 | -0.69481 |
| 5 | -1.3074E+04 | -0.0030535 | -0.093633 | 1.2559 | -6.9768 | 19.165 | -31.516 | 31.557 | -17.405 | 3.9953 |
| 6 | -42.656 | -0.46958 | 1.0809 | -0.69317 | -10.855 | 46.905 | -94.241 | 105.17 | -62.546 | 15.443 |
| 7 | -21.568 | -0.51559 | 1.7548 | -6.1122 | 13.799 | -21.791 | 26.708 | -24.296 | 13.582 | -3.3514 |
| 8 | -4.3459 | -1.2494 | 1.4552 | 4.1347 | -32.111 | 86.959 | -117.32 | 80.176 | -23.915 | 1.5033 |
| 9 | -13.734 | 0.851 | -10.21 | 63.979 | -260.55 | 642.7 | -971.28 | 893.61 | -464.8 | 105.29 |
| 10 | -0.42471 | 2.9387 | -14.053 | 81.299 | -317.99 | 795.75 | -1266.9 | 1243 | -683.67 | 160.21 |
| 11 | -134.87 | -15.933 | 45.406 | -90.038 | 296.01 | -862.92 | 1489 | -1455.2 | 754.14 | -161.41 |
| 12 | -5.9142 | -10.855 | 51.917 | -217.26 | 687 | -1497.8 | 2137.3 | -1890.3 | 935.05 | -197.05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.101 | mm | 0.0164 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
