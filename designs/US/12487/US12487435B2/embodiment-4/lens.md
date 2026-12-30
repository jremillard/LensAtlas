# Miniature camera lens, 5 elements, 3.01 mm, f/2.47

- lens: US12487435B2/embodiment-4
- source: US12487435B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.47
- half_field_deg: 43.78
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens assembly and photographing module". It has 5
elements and 10 aspheric surfaces. The focal length is 3.01 mm at f/2.47, with a half field of 43.78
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
- Half field: 43.785 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 0.905 | 0.371 | 1.545 / 56 | element 1, asphere |
| 3 | 2.665 | 0.039 | air | asphere |
| 4 | -24.945 | 0.181 | 1.671 / 19.2 | element 2, asphere |
| 5 | 17.042 | 0.308 | air | asphere |
| 6 | -3.494 | 0.181 | 1.671 / 19.2 | element 3, asphere |
| 7 | -5.33 | 0.245 | air | asphere |
| 8 | -1.892 | 0.561 | 1.545 / 56 | element 4, asphere |
| 9 | -0.812 | 0.326 | air | asphere |
| 10 | -1.68 | 0.343 | 1.545 / 56 | element 5, asphere |
| 11 | 2.415 | 0.422 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.8197 | 1.0927E+00 | -2.2072E+00 | 4.1651E+00 | -5.9615E+00 | 1.2343E+01 | -3.2619E+01 | 1.1007E+01 |
| 3 | -0.63828 | -1.3716E-01 | -1.0691E-01 | -5.0718E+00 | 4.1729E+01 | -1.7007E+02 | 2.9936E+02 | -1.7809E+02 |
| 4 | 99.712 | 9.5684E-02 | 7.6442E-01 | -6.7473E+00 | 5.6368E+01 | -2.1524E+02 | 3.7236E+02 | -2.0511E+02 |
| 5 | -128.96 | 2.4572E-01 | 2.4537E+00 | -1.6593E+01 | 8.8738E+01 | -1.891E+02 | 2.8321E+01 | 3.6734E+02 |
| 6 | 30.811 | -4.4765E-01 | 3.5907E+00 | -3.9342E+01 | 2.4203E+02 | -8.6609E+02 | 1.6557E+03 | -1.3012E+03 |
| 7 | 38.109 | -2.4522E-01 | 7.1326E-02 | 2.1857E+00 | -1.5996E+01 | 4.2948E+01 | -4.9453E+01 | 2.1108E+01 |
| 8 | 1.7525 | -2.0315E-01 | 3.8543E-01 | 4.3253E-01 | -3.4724E+00 | 6.2349E+00 | -4.5305E+00 | 1.1921E+00 |
| 9 | -1.1669 | 5.5586E-02 | 7.8718E-02 | -4.3041E-01 | 1.2078E+00 | -1.3335E+00 | 6.3739E-01 | -1.1223E-01 |
| 10 | -0.3921 | 3.8478E-02 | 2.4353E-02 | 1.7526E-02 | -2.2236E-02 | 8.5182E-03 | -1.466E-03 | 9.8814E-05 |
| 11 | -24.52 | -1.2509E-01 | 7.8906E-02 | -4.2296E-02 | 1.4749E-02 | -3.1634E-03 | 3.747E-04 | -1.8588E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
