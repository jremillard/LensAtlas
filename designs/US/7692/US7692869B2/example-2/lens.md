# Camera lens, 14 elements, 7.41 mm, f/3.43

- lens: US7692869B2/example-2
- source: US7692869B2
- example: Example 2, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.41
- f_number: 3.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens unit". It has
14 elements and 5 aspheric surfaces. The focal length is 7.41 mm at f/3.43.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.516 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 21.158 | 0.307 | air |  |
| 3 | 21.887 | 2.986 | 1.4875 / 70.44 | element 2 |
| 4 | 244.645 | 0.2 | air |  |
| 5 | 24.403 | 2.456 | 1.70724 / 46.83 | element 3 |
| 6 | 200.353 | 0.921 | air |  |
| 7 | -61.699 | 0.8 | 1.87957 / 38.32 | element 4 |
| 8 | 8.735 | 7.622 | air | asphere |
| 9 | infinity | 6.618 | air |  |
| 10 | -10.602 | 0.7 | 1.70144 / 47.12 | element 5 |
| 11 | 25.765 | 0.231 | air |  |
| 12 | 28.977 | 1.658 | 1.84666 / 23.78 | element 6 |
| 13 | -20.746 | 0.2 | air |  |
| 14 | -4476.075 | 0.6 | 1.8727 / 34.13 | element 7 |
| 15 | 11210.762 | 16.357 | air |  |
| 16 | infinity | 0.5 | air |  |
| 17 | 7.985 | 4 | 1.56625 / 40.95 | element 8, asphere |
| 18 | 41.008 | 2.257 | air |  |
| 19 | 9.071 | 3.54 | 1.497 / 81.61 | element 9 |
| 20 | -6.982 | 0.71 | 1.84666 / 23.78 | element 10 |
| 21 | 381.52 | 1.307 | air |  |
| 22 | -23.246 | 3.141 | 1.883 / 40.8 | element 11 |
| 23 | 17.164 | 0.5 | air | asphere |
| 24 | 11.797 | 1.738 | 1.59701 / 36.17 | element 12 |
| 25 | -142.881 | 4.196 | air |  |
| 26 | 26.735 | 5 | 1.53048 / 55.72 | element 13, asphere |
| 27 | -12.686 | 0.5 | air | asphere |
| 28 | -13.062 | 1 | 1.883 / 40.8 | element 14 |
| 29 | -37.955 | 5.219 | air |  |
| 30 | infinity | 1.357 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.85391E-04 | -2.43083E-06 | -7.94612E-09 |
| 17 | 0 | -3.3897E-05 | -2.63181E-08 | 0 |
| 23 | 0 | 4.76221E-04 | 1.26398E-06 | 3.8931E-08 |
| 26 | 0 | 1.37369E-05 | -2.17983E-06 | 0 |
| 27 | 0 | 2.26354E-06 | -3.5579E-06 | 4.00382E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.41 | mm | 0.0296 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15, 25, 29 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
