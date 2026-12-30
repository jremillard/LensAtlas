# Camera lens, 4 elements, 3.24 mm, f/2.43

- lens: US7692877B2/embodiment-3
- source: US7692877B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.43
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for taking image".
It has 4 elements and 6 aspheric surfaces. The focal length is 3.24 mm at f/2.43, with a half field
of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 2.8933 | 0.83 | 1.729 / 54.6 | element 1 |
| 3 | infinity | 0.291 | air |  |
| 4 | -8.4027 | 0.35 | 1.583 / 30.2 | element 2, asphere |
| 5 | 3.0523 | 0.117 | air | asphere |
| 6 | 100 | 1.275 | 1.544 / 56.1 | element 3, asphere |
| 7 | -1.03978 | 0.07 | air | asphere |
| 8 | 1.34265 | 0.396 | 1.583 / 30.2 | element 4, asphere |
| 9 | 0.70556 | 0.45 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.1 |  |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.51822E-01 | 5.40017E-02 | -1.55531E-02 | 0 | 0 |
| 5 | 1.5087 | -1.64674E-02 | -6.52002E-02 | 6.06853E-02 | -2.86821E-02 | 2.11455E-03 |
| 6 | -1 | 1.51275E-01 | -1.46745E-01 | 8.90555E-02 | -2.82733E-02 | 2.83729E-03 |
| 7 | -0.695584 | 1.33339E-01 | -2.8029E-02 | -9.84134E-03 | 1.01028E-02 | 0 |
| 8 | -9.74527 | -8.33799E-02 | 1.81573E-02 | -1.14746E-02 | 3.67297E-03 | -3.69999E-04 |
| 9 | -3.64586 | -9.87783E-02 | 3.55715E-02 | -1.18544E-02 | 2.30026E-03 | -1.82793E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
