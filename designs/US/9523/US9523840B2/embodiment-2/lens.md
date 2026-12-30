# Miniature camera lens, 4 elements, 3.312 mm, f/2

- lens: US9523840B2/embodiment-2
- source: US9523840B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.312
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.312 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.555 | 0.5 | 1.5346 / 56.07 | element 1, asphere |
| 2 | 2.594 | 1.805 | air | asphere |
| 3 | 6.52 | 2.363 | 1.5346 / 56.07 | element 2, asphere |
| 4 | -3.956 | 0 | air | asphere |
| 5 | infinity | 0.62 | air | stop |
| 6 | 2.927 | 1.981 | 1.5346 / 56.07 | element 3, asphere |
| 7 | -2.234 | 0.1 | air | asphere |
| 8 | -1.66 | 0.606 | 1.6142 / 25.58 | element 4, asphere |
| 9 | -17.286 | 2.688 | air | asphere |
| 10 | infinity | 0.735 | 1.5168 / 64.16 |  |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 7.1967 | 3.881E-04 | 2.969E-04 | -1.044E-05 | 0 |
| 2 | 0.1471 | 7.79E-03 | -3.024E-04 | 6.836E-04 | 0 |
| 3 | 9.396 | -3.374E-03 | -8.706E-04 | 1.726E-04 | -8.132E-05 |
| 4 | 1.0842 | 5.767E-04 | 2.122E-03 | -1.058E-03 | 2.13E-04 |
| 6 | 0.051 | -4.225E-04 | 1.756E-04 | -3.422E-04 | 0 |
| 7 | -2.5091 | 1.039E-02 | 1.169E-03 | -7.28E-04 | 0 |
| 8 | -3.7936 | 1.336E-02 | 5.753E-04 | -4.55E-04 | 0 |
| 9 | 0 | 6.805E-02 | -1.624E-02 | 4.816E-03 | -5.549E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3124 | mm | 0.0132 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
