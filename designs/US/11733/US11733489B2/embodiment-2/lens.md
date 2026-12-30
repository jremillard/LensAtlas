# Miniature camera lens, 5 elements, 4.35 mm, f/2.1

- lens: US11733489B2/embodiment-2
- source: US11733489B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.35
- f_number: 2.1
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 8 aspheric surfaces. The focal length is 4.35 mm at
f/2.1, with a half field of 38.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.213 | 0.735 | 1.53 / 55.6 | element 1, asphere |
| 2 | 1.22 | 3.176 | air | asphere |
| 3 | infinity | -0.062 | air | stop |
| 4 | 5.198 | 1.472 | 1.53 / 55.6 | element 2, asphere |
| 5 | -2.312 | 0.151 | air | asphere |
| 6 | 11.671 | 0.887 | 1.64 / 22.5 | element 3, asphere |
| 7 | 1.965 | 0.35 | air | asphere |
| 8 | 7.05 | 1.687 | 1.73 / 54.7 | element 4 |
| 9 | -4.152 | 0.04 | air |  |
| 10 | -19.718 | 0.61 | 1.64 / 22.5 | element 5, asphere |
| 11 | 14.493 | 0.873 | air | asphere |
| 12 | infinity | 0.7 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.55824 | -0.0092834 | -0.00090986 | 6.4154e-05 | -3.9624e-06 | -1.0785e-07 | 2.0235e-08 | -3.1521e-09 |
| 2 | -0.78883 | 0.00075723 | 4.399e-05 | -0.00059174 | 0.00045262 | -6.251e-05 | -5.3664e-06 | 2.4525e-06 |
| 4 | 5.0117 | 0.0011268 | -0.01561 | 0.016454 | -0.011033 | 0.0038599 | -0.00066538 | 3.7018e-05 |
| 5 | -0.68544 | 0.044654 | -0.024191 | 0.009684 | -0.0028098 | 0.0003609 | 1.6336e-05 | -8.31e-06 |
| 6 | 32.919 | -0.012536 | -0.0033253 | 0.0035342 | -0.0019882 | 0.00058915 | -8.8271e-05 | 4.7717e-06 |
| 7 | -3.743 | -0.030277 | 0.018064 | -0.0061945 | 0.00078379 | 0.00021886 | -8.4886e-05 | 8.0818e-06 |
| 10 | 44.191 | -0.037034 | 0.0035902 | -0.0003619 | 0.00011134 | 2.8361e-06 | -3.5154e-06 | 2.0937e-07 |
| 11 | 7.9456 | -0.024001 | 0.0043152 | -0.00017107 | -3.8276e-05 | 2.2343e-05 | -4.2263e-06 | 2.5103e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.045 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.389 mm and the patent prints 4.35. Real rays focus sharply at the
  printed image plane.
