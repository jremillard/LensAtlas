# Miniature camera lens, 5 elements, 3.398 mm, f/2.45

- lens: US9465193B2/embodiment-5
- source: US9465193B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.398
- f_number: 2.45
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system". It
has 5 elements and 9 aspheric surfaces. The focal length is 3.398 mm at f/2.45, with a half field of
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
| 1 | 1.317 | 0.6339 | 1.53156 | element 1, asphere |
| 2 | -6.0634 | 0 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 6.6704 | 0.3 | 1.634 / 23.9 | element 2, asphere |
| 5 | 1.6144 | 0.232 | air | asphere |
| 6 | 9.3977 | 0.355 | 1.53156 | element 3, asphere |
| 7 | infinity | 0.3262 | air |  |
| 8 | -3.3775 | 0.4787 | 1.634 / 23.9 | element 4, asphere |
| 9 | -5.0958 | 0.055 | air | asphere |
| 10 | 1.4755 | 0.5261 | 1.53156 | element 5, asphere |
| 11 | 1.1182 | 0.1657 | air | asphere |
| 12 | infinity | 0.3 | 1.62 / 64 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.16083 | -2.6704E-02 | 2.9338E-02 | -2.0099E-01 | 2.48E-01 | -2.0019E-01 | 0 |
| 2 | -45.383 | 1.1913E-02 | -1.3865E-02 | -5.5818E-02 | -2.763E-01 | 4.6606E-01 | 0 |
| 4 | 43.205 | -3.2452E-02 | 2.7084E-01 | -6.0181E-01 | 7.088E-01 | -1.758E-01 | 0 |
| 5 | -7.6099 | 1.5519E-01 | 1.779E-01 | -4.4645E-01 | 6.4755E-01 | 5.7602E-03 | 0 |
| 6 | -765.38 | 2.0095E-02 | -7.6563E-02 | 3.7286E-02 | 1.5787E-01 | -4.5503E-01 | 0 |
| 8 | -167.63 | -5.8395E-02 | 1.6349E-02 | -2.739E-01 | 2.6753E-01 | -1.0632E-01 | -7.0132E-02 |
| 9 | 12.243 | 2.7568E-02 | -6.5948E-02 | 3.0434E-02 | -5.2851E-03 | -5.8282E-03 | 2.6442E-03 |
| 10 | -16.82 | -2.4472E-01 | 7.3622E-02 | 1.2465E-02 | -7.3749E-03 | 3.9514E-04 | 9.9209E-05 |
| 11 | -7.4201 | -1.4069E-01 | 5.2461E-02 | -1.8909E-02 | 3.5234E-03 | -3.1095E-04 | 2.58E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.398 | mm | 0.0136 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
