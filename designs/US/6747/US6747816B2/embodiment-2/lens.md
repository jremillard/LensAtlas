# Camera lens, 4 elements, 1 mm, f/2.95

- lens: US6747816B2/embodiment-2
- source: US6747816B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.95
- half_field_deg: 35.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle, single focus lens". It
has 4 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.95, with a half field of
35.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.329 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.5945 | 0.1562 | 1.51823 / 59 | element 1 |
| 2 | 0.9375 | 0.1562 | air |  |
| 3 | 3.5022 | 0.714 | 1.7433 / 49.2 | element 2, asphere |
| 4 | -1.0881 | 0.658 | air | asphere |
| 5 | 12.6054 | 0.1339 | 1.9229 / 20.9 | element 3 |
| 6 | 2.4901 | 0.0335 | air |  |
| 7 | 13.1652 | 0.7656 | 1.497 / 81.6 | element 4, asphere |
| 8 | -0.6009 | 0.9371 | air | asphere |
| 9 | infinity | 0.2901 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.045513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.00058 | 4.3921E-01 | -7.39E-01 | 1.9954E+00 | -1.2459E+00 |
| 4 | 0.06193 | 4.9801E-01 | -1.185E+00 | 3.3501E+00 | -3.014E+00 |
| 7 | 0.00038 | -1.4781E-01 | 4.3575E+00 | -2.2179E+00 | -7.0543E+00 |
| 8 | -0.19681 | 4.3212E-01 | 1.7543E+00 | -3.9582E+00 | 1.6421E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the second and the third lens.
