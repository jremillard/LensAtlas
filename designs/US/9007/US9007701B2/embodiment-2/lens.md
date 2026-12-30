# Miniature camera lens, 3 elements, 1.66 mm, f/2.45

- lens: US9007701B2/embodiment-2
- source: US9007701B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 2.45
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
pickup". It has 3 elements and 6 aspheric surfaces. The focal length is 1.66 mm at f/2.45, with a
half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.731593 | 0.262 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.443276 | 0.237 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.993817 | 0.928 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.573148 | -0.009 | air | asphere |
| 6 | infinity | 0.039 | air |  |
| 7 | 0.951903 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 8 | 0.542003 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.59558E-02 | -2.07534E-01 | -4.79786E+00 | 1.98405E+01 | -3.16355E+01 | -6.88757E+00 | 0 |
| 2 | 0 | 2.11554E-01 | -4.55336E+00 | 3.33125E+01 | -1.77722E+02 | 2.91273E-05 | 0 | 0 |
| 4 | -1 | 3.51833E-02 | 1.42755E+00 | -2.32877E+01 | 1.05266E+02 | 2.9125E-05 | 0 | 0 |
| 5 | -1 | -3.83937E-01 | 2.58638E+00 | -1.51992E+01 | 3.29019E+01 | -2.57894E+01 | -7.60266E-01 | 0 |
| 7 | -12.6548 | -1.10423E-02 | -1.18052E+00 | 1.18837E+00 | 1.18758E+01 | -5.00173E+01 | -1.04396E+01 | 1.62333E+02 |
| 8 | -1 | -2.0483E+00 | 6.48125E+00 | -1.59166E+01 | 2.11496E+01 | -1.39605E+01 | 6.03024E+00 | 3.02879E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
