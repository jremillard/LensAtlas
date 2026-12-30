# Miniature camera lens, 5 elements, 3.852 mm, f/2.082

- lens: US9915809B1/embodiment-1
- source: US9915809B1
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.852
- f_number: 2.082
- half_field_deg: 39.985
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 3.852 mm at f/2.082, with a half field of
39.985 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.267 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.339 | 0.616 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 7.497 | 0.043 | air | asphere |
| 3 | -20.263 | 0.224 | 1.651 / 21.51 | element 2, asphere |
| 4 | 6.025 | 0.339 | air | asphere |
| 5 | -38.494 | 0.193 | 1.689 / 31.3 | element 3, asphere |
| 6 | 397.495 | 0.439 | air | asphere |
| 7 | -4.509 | 0.721 | 1.5441 / 56.04 | element 4, asphere |
| 8 | -1.051 | 0.318 | air | asphere |
| 9 | -3.742 | 0.396 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.507 | 0.341 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.66293 | 3.3903E-02 | 1.2522E-02 | 1.573E-02 | -4.4853E-02 | -2.3437E-03 | 5.8639E-02 | -8.5119E-02 |
| 2 | 55.824 | -1.6738E-01 | 2.2277E-01 | -1.7236E-01 | -4.9006E-02 | -3.1577E-02 | -5.7653E-03 | 5.3998E-02 |
| 3 | 222.65 | -4.553E-02 | 3.1551E-01 | -2.6168E-01 | 8.1013E-02 | 5.6053E-02 | -2.3455E-01 | 2.4544E-01 |
| 4 | 33.32 | 5.9417E-02 | 2.3744E-01 | -2.3693E-01 | -2.8761E-03 | 2.4066E-01 | 5.4944E-01 | -7.2845E-01 |
| 5 | 2218.7 | -2.4729E-01 | -3.8346E-02 | 1.5786E-01 | -7.1382E-01 | 2.9645E-01 | 1.6937E+00 | -1.7377E+00 |
| 6 | -99.036 | -1.9199E-01 | -1.5861E-02 | 2.836E-02 | -8.1837E-02 | -4.5798E-02 | 3.3119E-01 | -1.9797E-01 |
| 7 | 2.7812 | 1.5501E-04 | -8.644E-03 | 2.709E-02 | -4.4997E-02 | 2.6509E-02 | -3.1012E-03 | -9.8139E-04 |
| 8 | -3.4314 | -5.6609E-02 | 2.2957E-02 | 2.1039E-02 | -1.4481E-02 | 2.3835E-03 | 4.19E-04 | -1.3913E-04 |
| 9 | -26.734 | -1.1784E-01 | 4.8176E-02 | -8.7605E-03 | 7.6445E-04 | -2.5497E-06 | -3.4883E-06 | -1.3589E-08 |
| 10 | -10.966 | -7.4109E-02 | 2.6353E-02 | -7.0089E-03 | 9.5824E-04 | -2.9656E-05 | -8.5861E-06 | 7.8918E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.852 | mm | 0.0154 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 39.985 deg | 3.261 | mm | 0.0978 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
