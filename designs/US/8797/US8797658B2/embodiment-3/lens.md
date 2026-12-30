# Miniature camera lens, 3 elements, 1.57 mm, f/2.5

- lens: US8797658B2/embodiment-3
- source: US8797658B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.5
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Capturing lens system". It has
3 elements and 6 aspheric surfaces. The focal length is 1.57 mm at f/2.5, with a half field of 35.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 0.799 | 0.346 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.762 | 0.222 | air | asphere |
| 4 | -0.756 | 0.388 | 1.64 / 23.3 | element 2, asphere |
| 5 | -1.338 | 0.158 | air | asphere |
| 6 | 0.606 | 0.349 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.57 | 0.3 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.425 | 4.1692E-02 | 4.0364E-01 | -1.3354E+01 | -4.5796E+01 | 1.4674E+02 | 0 | 0 |
| 3 | -1 | -9.1365E-01 | -3.6568E+00 | 6.809E+00 | -2.5474E+02 | 9.0107E+02 | 0 | 0 |
| 4 | -0.75782 | -4.9133E-01 | -2.2217E+01 | 2.6819E+02 | -1.7193E+03 | 4.32E+03 | 0 | 0 |
| 5 | 1.7359 | -1.9236E+00 | 1.0152E+01 | -2.7468E+01 | 8.2052E+01 | -1.094E+02 | 7.3301E+01 | 0 |
| 6 | -3.0988 | -2.3795E+00 | 5.6827E+00 | -8.1379E+00 | 6.6061E+00 | -2.1887E+00 | 0 | 0 |
| 7 | -2.458 | -1.4298E+00 | 2.7731E+00 | -3.4201E+00 | 1.7988E+00 | 4.6538E-01 | -1.0807E+00 | 3.9808E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
