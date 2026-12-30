# Miniature camera lens, 5 elements, 3.391 mm, f/2.45

- lens: US9465193B2/embodiment-4
- source: US9465193B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.391
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.391 mm at f/2.45, with a half field of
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
| 1 | 1.3147 | 0.625 | 1.53556 | element 1, asphere |
| 2 | -5.158 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 8.4444 | 0.3 | 1.64 / 23 | element 2, asphere |
| 5 | 1.6052 | 0.2317 | air | asphere |
| 6 | 9.0922 | 0.355 | 1.53556 | element 3, asphere |
| 7 | infinity | 0.3228 | air |  |
| 8 | -3.3656 | 0.4599 | 1.64 / 23 | element 4, asphere |
| 9 | -5.2397 | 0.0708 | air | asphere |
| 10 | 1.5096 | 0.5522 | 1.53556 | element 5, asphere |
| 11 | 1.1614 | 0.1683 | air | asphere |
| 12 | infinity | 0.3 | 1.62 / 64 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.16285 | -2.4848E-02 | 9.009E-03 | -1.4106E-01 | 1.343E-01 | -1.454E-01 | 0 |
| 2 | -36.038 | 1.068E-02 | -9.6561E-03 | -6.0908E-02 | -3.6815E-01 | 5.4999E-01 | 0 |
| 4 | 42.241 | -3.0145E-02 | 3.2733E-01 | -6.8137E-01 | 7.4217E-01 | -1.7995E-01 | 0 |
| 5 | -7.6703 | 1.4022E-01 | 2.2336E-01 | -4.6101E-01 | 6.245E-01 | 8.4205E-03 | 0 |
| 6 | -680.06 | 6.8815E-03 | -7.1967E-02 | 9.9475E-02 | -1.7622E-03 | -2.791E-01 | 0 |
| 8 | -151.44 | -5.0609E-02 | 4.6033E-03 | -2.3644E-01 | 1.8201E-01 | 1.0826E-02 | -1.3198E-01 |
| 9 | 13.452 | 1.7108E-02 | -5.7928E-02 | 2.3421E-02 | 3.2212E-03 | -1.1979E-02 | 4.1626E-03 |
| 10 | -15.81 | -2.4579E-01 | 7.3575E-02 | 1.3228E-02 | -7.5766E-03 | 3.4911E-04 | 1.1215E-04 |
| 11 | -7.0223 | -1.4484E-01 | 5.8135E-02 | -2.1283E-02 | 3.9062E-03 | -2.7554E-04 | 1.1492E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.391 | mm | 0.0136 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
