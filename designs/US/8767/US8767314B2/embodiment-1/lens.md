# Zoom lens, 8 elements, 4.7 to 22.33 mm, f/2.86 to 6.82

- lens: US8767314B2/embodiment-1
- source: US8767314B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.33
- f_number: 2.86 to 6.82
- half_field_deg: 40.04 to 10.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing device
having the same". It has 8 elements and 8 aspheric surfaces. The focal length is 4.7 to 22.33 mm at
f/2.86 to 6.82, with a half field of 40.04 to 10.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.86 | 40.04 | 18.933 | 5.647 | 2.453 |
| 2 | 10.34 | 4.1 | 20.92 | 6.118 | 11.325 | 2.453 |
| 3 | 22.33 | 6.82 | 10.03 | 0.551 | 23.49 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.653 | 0.6 | 1.603 / 60.7 | element 1 |
| 2 | 6.395 | 2.06 | air |  |
| 3 | 10.802 | 0.92 | 1.544 / 56 | element 2, asphere |
| 4 | 7.525 | 0.66 | air | asphere |
| 5 | 8.876 | 1.59 | 1.634 / 23.9 | element 3, asphere |
| 6 | 16.726 | d6 | air | asphere |
| 7 | 5.298 | 1.61 | 1.804 / 46.5 | element 4 |
| 8 | -9.628 | 0.005 | 1.514 / 42.8 | element 5 |
| 9 | -9.628 | 0.8 | 1.699 / 30.1 | element 6 |
| 10 | 18.153 | 0.52 | air |  |
| 11 | 57.367 | 0.87 | 1.634 / 23.9 | element 7, asphere |
| 12 | 9.298 | d12 | air | asphere |
| 13 | 36.239 | 1.85 | 1.544 / 56 | element 8, asphere |
| 14 | -15.888 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 4.30375E-04 | -4.944706E-05 | 9.962142E-07 | -3.465797E-09 |
| 4 | -1 | 4.389406E-04 | -5.357607E-05 | 5.107936E-07 | 5.970346E-09 |
| 5 | -1 | -2.614729E-04 | 1.658909E-05 | -8.600491E-07 | 3.502732E-09 |
| 6 | -1 | -5.409022E-04 | 1.334616E-05 | -3.429275E-07 | -5.836463E-09 |
| 11 | -1 | 1.958219E-03 | -2.418694E-04 | 3.964571E-05 | -4.643568E-06 |
| 12 | -1 | 5.356781E-03 | -6.6212E-05 | 4.656756E-05 | -4.737555E-06 |
| 13 | -1 | 4.594606E-04 | -2.805425E-05 | 8.392772E-07 | 0 |
| 14 | -1 | 1.056299E-03 | -7.175277E-05 | 2.487669E-06 | -2.450463E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.34 | mm | 0.0414 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 22.33 | mm | 0.0893 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
