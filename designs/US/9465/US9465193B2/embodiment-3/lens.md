# Miniature camera lens, 5 elements, 3.385 mm, f/2.45

- lens: US9465193B2/embodiment-3
- source: US9465193B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.385
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.385 mm at f/2.45, with a half field of
33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2871 | 0.623 | 1.53556 | element 1, asphere |
| 2 | -5.1478 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 11.0443 | 0.3 | 1.64 / 23 | element 2, asphere |
| 5 | 1.6503 | 0.2294 | air | asphere |
| 6 | 9.5136 | 0.355 | 1.53556 | element 3, asphere |
| 7 | infinity | 0.3257 | air |  |
| 8 | -3.101 | 0.4616 | 1.64 / 23 | element 4, asphere |
| 9 | -5.0681 | 0.0635 | air | asphere |
| 10 | 1.5041 | 0.5686 | 1.53556 | element 5, asphere |
| 11 | 1.1996 | 0.1631 | air | asphere |
| 12 | infinity | 0.3 | 1.62 / 64 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.12689 | -2.0716E-02 | 3.3191E-03 | -9.5519E-02 | 7.3232E-02 | -1.1237E-01 | 0 |
| 2 | -82.506 | 1.5087E-02 | -1.9787E-02 | -5.289E-02 | -3.4053E-01 | 4.6899E-01 | 0 |
| 4 | 98.151 | 1.5263E-02 | 2.2676E-01 | -5.9637E-01 | 6.8513E-01 | -1.8012E-01 | 0 |
| 5 | -7.2366 | 1.298E-01 | 2.5181E-01 | -4.9181E-01 | 6.4065E-01 | 1.2023E-02 | 0 |
| 6 | -855.18 | 6.2616E-03 | -9.369E-02 | 1.9217E-01 | -1.7087E-01 | -1.4146E-01 | 0 |
| 8 | -122.49 | -5.9598E-02 | 2.2654E-02 | -2.3616E-01 | 1.1751E-01 | 1.0851E-01 | -1.8418E-01 |
| 9 | 12.551 | -5.5093E-04 | -2.4523E-02 | -1.17E-02 | 2.5212E-02 | -1.9712E-02 | 5.3291E-03 |
| 10 | -15.118 | -2.4414E-01 | 7.2152E-02 | 1.4196E-02 | -7.8224E-03 | 3.1412E-04 | 1.2614E-04 |
| 11 | -6.731 | -1.4403E-01 | 5.8588E-02 | -2.1676E-02 | 4.0813E-03 | -2.8503E-04 | 6.4991E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.385 | mm | 0.0135 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
