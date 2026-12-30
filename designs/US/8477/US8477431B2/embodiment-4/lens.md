# Miniature camera lens, 6 elements, 3.73 mm, f/2.9

- lens: US8477431B2/embodiment-4
- source: US8477431B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.9
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.73 mm at f/2.9, with a
half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.63001 | 0.463 | 1.53 / 55.8 | element 1, asphere |
| 2 | 4.0677 | 0.136 | air | asphere |
| 3 | 2.44319 | 0.329 | 1.53 / 55.8 | element 2, asphere |
| 4 | 17.4867 | 0.015 | air | asphere |
| 5 | infinity | 0.196 | air | stop |
| 6 | -5.9057 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.4763 | 0.167 | air | asphere |
| 8 | 12.1834 | 0.538 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.49433 | 0.565 | air | asphere |
| 10 | -1.53833 | 0.526 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.82277 | 0.116 | air | asphere |
| 12 | 33.8022 | 0.641 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.00828 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -27.5458 | 1.82754E-01 | -1.70924E-01 | 1.667E-01 | -9.30687E-02 | 4.90855E-02 | -2.3955E-02 |
| 2 | -1 | -3.12646E-02 | 1.79123E-02 | 1.85154E-02 | 1.86333E-01 | -5.62962E-01 | 3.20589E-01 |
| 3 | -9.80898 | -4.73071E-02 | -1.36338E-01 | 3.80691E-01 | -1.24584E+00 | 1.41232E+00 | -6.99005E-01 |
| 4 | -1 | -1.13135E-01 | -1.61135E-01 | 3.3092E-01 | -6.92339E-01 | 4.54029E-01 | -1.16216E-01 |
| 6 | -1 | -1.32644E-01 | -3.2413E-02 | 2.70111E-01 | -6.47992E-01 | 3.50501E-01 | 0 |
| 7 | 34.0892 | -1.33611E-01 | -1.23323E-02 | 9.25946E-02 | -2.02492E-01 | 8.01397E-03 | 0 |
| 8 | 49.9725 | -6.64159E-02 | 5.93563E-02 | -1.86895E-01 | 2.75521E-01 | -2.22954E-01 | 4.97004E-02 |
| 9 | 0.169625 | -3.16735E-02 | -1.21053E-03 | -1.30948E-02 | -5.41875E-03 | 0 | 0 |
| 10 | 0.258999 | 4.35393E-02 | 2.2438E-03 | -3.33553E-03 | 1.2338E-03 | 0 | 0 |
| 11 | -3.24811 | -1.48087E-01 | 1.53978E-01 | -1.33516E-01 | 7.0553E-02 | -1.42785E-02 | 7.82198E-04 |
| 12 | -1 | -6.60962E-02 | -1.5001E-02 | 8.59726E-03 | -1.2189E-03 | -2.57862E-06 | 4.29108E-05 |
| 13 | -6.54612 | -6.85887E-02 | 2.31571E-02 | -8.02445E-03 | 1.60084E-03 | -1.81849E-04 | 8.93878E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0074 mm, and at least 0.0096 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
