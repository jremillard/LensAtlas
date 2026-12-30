# Miniature camera lens, 4 elements, 2.785 mm, f/2.05

- lens: US11353683B2/embodiment-2
- source: US11353683B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.785
- f_number: 2.05
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.785 mm at f/2.05, with a half field of
38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.073 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.741 | 0.734 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -6.506 | 0.061 | air | asphere |
| 3 | 2.798 | 0.23 | 1.661 / 20.53 | element 2, asphere |
| 4 | 1.718 | 0.375 | air | asphere |
| 5 | -3.345 | 0.838 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -0.805 | 0.03 | air | asphere |
| 7 | 2.436 | 0.389 | 1.5444 / 55.82 | element 4, asphere |
| 8 | 0.62 | 0.5 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 10 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.0124 | 2.0607E-02 | 4.3988E-01 | -3.2414E+00 | 9.8585E+00 | -1.7087E+01 | 1.4755E+01 | -4.5875E+00 |
| 2 | -71.045 | -6.0477E-01 | 1.1738E-01 | 6.7296E+00 | -2.8535E+01 | 5.5074E+01 | -5.255E+01 | 1.9884E+01 |
| 3 | -21.365 | -4.9514E-01 | -5.1039E-01 | 1.1285E+01 | -4.2866E+01 | 8.2485E+01 | -8.1396E+01 | 3.2663E+01 |
| 4 | 1.488 | -2.8751E-01 | 4.4608E-01 | -1.3484E+00 | 7.0813E+00 | -1.8777E+01 | 2.3354E+01 | -1.092E+01 |
| 5 | 12.338 | 1.5757E-01 | -4.577E-01 | 2.0827E-01 | 1.7853E+00 | -4.0681E+00 | 3.7094E+00 | -1.237E+00 |
| 6 | -1.7097 | 3.4096E-01 | -1.1014E+00 | 1.963E+00 | -2.4043E+00 | 2.0005E+00 | -9.0318E-01 | 1.6032E-01 |
| 7 | -54.937 | -3.6557E-01 | 7.2889E-02 | 1.3384E-01 | -7.6724E-02 | 1.1106E-02 | 1.3257E-03 | -3.53E-04 |
| 8 | -4.6732 | -2.7101E-01 | 2.2552E-01 | -1.4262E-01 | 6.0008E-02 | -1.5844E-02 | 2.3289E-03 | -1.4333E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.785 | mm | 0.0111 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
