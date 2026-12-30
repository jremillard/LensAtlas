# Miniature camera lens, 7 elements, 4.065 mm, f/1

- lens: US11137579B2/embodiment-1
- source: US11137579B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.065
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising seven lenses of +--++--, ++-+++- or ++--++- refractive powers". It has 7 elements and 13
aspheric surfaces. The focal length is 4.065 mm at f/1.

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
| 1 | 2.163 | 0.571 | 1.5438 / 56.03 | element 1, asphere |
| 2 | 5.494 | 0.068 | air | asphere |
| 3 | 3.878 | 0.392 | 1.661 / 20.53 | element 2, asphere |
| 4 | 3.06 | 0.496 | air | asphere |
| 5 | -4.876 | 0.209 | 1.661 / 20.53 | element 3, asphere |
| 6 | -6.985 | 0.034 | air | asphere |
| 7 | 7.046 | 0.49 | 1.5438 / 56.03 | element 4, asphere |
| 8 | -264.433 | 0.525 | air | asphere |
| 9 | -60.511 | 0.876 | 1.5438 / 56.03 | element 5, asphere |
| 10 | -1.113 | 0.036 | air | asphere |
| 11 | -6.31 | 0.358 | 1.8727 / 23.25 | element 6, asphere |
| 12 | -7.628 | 0.279 | air | asphere |
| 13 | -4.252 | 0.311 | 1.5438 / 56.03 | element 7, asphere |
| 14 | 1.336 | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.405 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.08359 | 1.1053E-02 | 6.0047E-03 | -1.8777E-03 | 1.6003E-03 | 1.9599E-03 | 5.7286E-04 | -9.7705E-04 |
| 2 | -84.713 | -4.4455E-03 | 1.8224E-03 | 5.0208E-03 | -9.4957E-04 | -4.7216E-03 | -1.305E-03 | 1.527E-03 |
| 3 | -23.656 | -2.8018E-02 | -7.1284E-03 | 2.6912E-03 | -3.7667E-03 | 1.1296E-03 | -2.1904E-04 | 8.4268E-04 |
| 4 | -4.0229 | -6.5252E-03 | -1.2712E-02 | -1.0869E-03 | -1.4324E-03 | 4.7019E-04 | 3.9746E-04 | 4.1805E-03 |
| 5 | 16.383 | -6.75E-03 | -4.219E-02 | -2.4444E-02 | 3.1314E-04 | 3.8525E-03 | -5.9893E-03 | 1.4913E-03 |
| 6 | 23.732 | -7.1542E-03 | -3.6143E-02 | -5.3612E-03 | 5.5801E-03 | 4.1053E-03 | 5.4795E-04 | -2.4571E-03 |
| 7 | 7.5495 | -6.2764E-02 | 1.1203E-02 | 3.4762E-03 | -3.4135E-04 | -1.867E-04 | 6.9992E-05 | -2.3452E-05 |
| 8 | 89.368 | -6.3459E-02 | 1.849E-03 | -2.7993E-04 | -1.0561E-03 | -2.3173E-04 | 1.7931E-04 | 1.4989E-04 |
| 9 | -77.696 | -3.0765E-02 | 1.8468E-03 | 1.7306E-03 | -1.2467E-03 | -1.3578E-04 | 3.5246E-05 | 1.1E-05 |
| 10 | -3.8261 | -5.7223E-02 | 1.8554E-02 | -1.966E-04 | -1.8741E-04 | -4.6606E-05 | 3.1382E-06 | -2.9339E-06 |
| 11 | 2.8756 | -1.2353E-02 | 1.0155E-04 | 1.0505E-04 | 9.4233E-06 | 2.6515E-06 | 6.4006E-07 | -1.7202E-08 |
| 12 | -27.044 | -1.1017E-02 | 2.2877E-04 | 3.9649E-05 | 3.3702E-06 | -8.0932E-07 | -2.1171E-08 | 7.5742E-08 |
| 13 | 0.13353 | -5.7568E-04 | 2.4355E-03 | 1.6024E-05 | -1.5242E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.065 | mm | 0.0163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
