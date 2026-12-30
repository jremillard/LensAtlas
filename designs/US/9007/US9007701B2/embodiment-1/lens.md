# Miniature camera lens, 3 elements, 1.66 mm, f/2.45

- lens: US9007701B2/embodiment-1
- source: US9007701B2
- example: Embodiment 1, in text.md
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
| 1 | 1.024749 | 0.26 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.627784 | 0.244 | air | asphere |
| 3 | infinity | 0.037 | air | stop |
| 4 | 5.388287 | 0.763 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.534619 | -0.12 | air | asphere |
| 6 | infinity | 0.15 | air |  |
| 7 | 0.917181 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 8 | 0.508399 | 0.6 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.85089E-01 | 8.09493E-01 | -6.55865E+00 | 2.46357E+01 | -3.23734E+01 | 3.3875E-05 | 0 |
| 2 | 0 | 1.20102E+00 | 7.77921E+00 | -6.35544E+01 | 5.02402E+02 | 3.37193E-05 | 0 | 0 |
| 4 | -1 | 5.78415E-02 | 7.76011E-01 | -1.36539E+01 | 3.85854E+01 | 3.37163E-05 | 0 | 0 |
| 5 | -1 | -1.88878E-01 | 1.11509E+00 | -1.08805E+01 | 2.47055E+01 | -2.46511E+01 | 3.35488E-05 | 0 |
| 7 | -9.55189 | -2.73318E-01 | 3.22964E-01 | -4.00107E+00 | 1.78682E+01 | -4.97574E+01 | -1.03708E+01 | 1.63915E+02 |
| 8 | -1 | -2.44182E+00 | 8.21349E+00 | -2.12531E+01 | 2.77632E+01 | -1.43663E+01 | 5.50714E+00 | 3.40698E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
