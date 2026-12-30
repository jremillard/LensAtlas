# Miniature camera lens, 4 elements, 4.86 mm, f/2.2

- lens: US9207365B2/example-8
- source: US9207365B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.2
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.86 mm at f/2.2,
with a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.12245 | 0.93396 | 1.5199 / 64.2 | element 1, asphere |
| 2 | 36.06678 | 0.16854 | air | asphere |
| 3 | 5.79982 | 0.52564 | 1.65055 / 21.53 | element 2, asphere |
| 4 | 3.04856 | 0.82517 | air | asphere |
| 5 | -5.56787 | 0.8 | 1.54413 / 55.98 | element 3, asphere |
| 6 | -1.48105 | 0.09316 | air | asphere |
| 7 | 23.66683 | 0.8 | 1.53438 / 56.2 | element 4, asphere |
| 8 | 1.55398 | 1.1342 | air | asphere |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.01449298 | 1.843795E-02 | -1.105796E-02 | 1.86031E-03 | -2.45144E-03 | -4.6593E-04 | -3.4403E-04 |
| 2 | -1147.538435 | -6.283036E-02 | -1.765873E-02 | 1.550469E-02 | -4.05598E-03 | -6.0426E-04 | 0 |
| 3 | 3.14844805 | -6.897041E-02 | 1.039228E-02 | -3.498819E-02 | 5.620625E-02 | -2.628939E-02 | 4.1258E-03 |
| 4 | -0.4407084 | 1.57574E-03 | 5.43905E-03 | -9.10431E-03 | 6.11069E-03 | 7.2802E-03 | -3.44276E-03 |
| 5 | 12.09442763 | 6.095991E-02 | -1.939214E-02 | 1.420609E-02 | -5.76103E-03 | 3.0948E-04 | 2.3678E-04 |
| 6 | -5.15217881 | -2.285392E-02 | 1.946222E-02 | 1.71757E-03 | -1.40762E-03 | -2.669E-05 | 2.854E-05 |
| 7 | 89.41103384 | -7.50778E-02 | 7.74836E-03 | 4.18726E-03 | -1.54118E-03 | 1.9432E-04 | -6.41E-06 |
| 8 | -7.14609635 | -5.186921E-02 | 1.331282E-02 | -3.22927E-03 | 4.1286E-04 | -2.153E-05 | -6.9E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 30.6. It is the half angle: the full field of 61 degrees is usual for
  a telephone camera.
