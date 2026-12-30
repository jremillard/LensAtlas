# Miniature camera lens, 6 elements, 3.157 mm, f/2.1

- lens: US11340422B2/embodiment-3
- source: US11340422B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.157
- f_number: 2.1
- half_field_deg: 45.64
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.157 mm at f/2.1, with a half field of
45.64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.126 | 0.22 | 1.5445 / 55.99 | element 1, asphere |
| 2 | 4.546 | 0.035 | air | asphere |
| 3 | 2.662 | 0.4 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 13.421 | 0.175 | air | asphere |
| 5 | 2.995 | 0.23 | 1.6613 / 20.37 | element 3, asphere |
| 6 | 2.992 | 0.331 | air | asphere |
| 7 | -4.129 | 0.434 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -1.851 | 0.196 | air | asphere |
| 9 | -0.761 | 0.296 | 1.6713 / 19.24 | element 5, asphere |
| 10 | -1.22 | 0.039 | air | asphere |
| 11 | 1.025 | 0.888 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.116 | 0.943 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.094053 | -7.5701E-02 | 8.2162E-02 | -1.5364E-01 | 3.4827E-03 | 1.246E-01 | 1.4337E-01 | -2.5962E-01 |
| 2 | 8.6617 | 2.7998E-02 | 4.5593E-02 | -2.9339E-01 | -8.7697E-02 | 3.7894E-01 | 3.8493E-01 | -8.483E-01 |
| 3 | 1.7614 | 8.792E-02 | -2.6467E-02 | -2.4837E-01 | -1.0014E-01 | 1.9639E-01 | 2.5502E-01 | -7.5118E-01 |
| 4 | 0 | -1.2761E-01 | 5.2712E-04 | -1.6075E-01 | 3.5994E-02 | 5.5004E-02 | -1.6966E-01 | 1.0669E-01 |
| 5 | -5.4041 | -1.1861E-01 | -7.6983E-02 | -1.0411E-01 | 4.8263E-02 | 1.9493E-01 | 2.0662E-01 | -2.151E-01 |
| 6 | 3.009 | -4.6857E-02 | -1.0723E-01 | 9.8084E-03 | 8.1816E-02 | -3.7375E-05 | -2.8067E-02 | 2.9431E-02 |
| 7 | 0 | -1.4544E-01 | 5.1213E-02 | 3.5587E-02 | -2.3858E-02 | -7.3209E-03 | 8.0075E-02 | -7.6615E-02 |
| 8 | 1.3819 | -1.292E-01 | 5.4634E-02 | 2.9834E-02 | 1.0435E-02 | 1.1474E-02 | 5.9614E-03 | 6.8998E-04 |
| 9 | -5.8525 | -2.4932E-02 | -5.4171E-03 | 4.3528E-03 | -6.193E-04 | -4.1433E-03 | -1.8204E-03 | -1.2617E-04 |
| 10 | -4.8966 | 3.9983E-02 | -1.838E-02 | -1.4213E-03 | 2.5802E-04 | 2.1082E-04 | 8.7107E-05 | -1.1756E-05 |
| 11 | -7.2345 | -7.4583E-02 | 1.1057E-02 | 1.3011E-04 | -4.4009E-05 | -5.0722E-06 | -2.0335E-06 | 3.21E-07 |
| 12 | -4.3613 | -4.0088E-02 | 6.9169E-03 | -9.5203E-04 | 5.3151E-05 | -4.6273E-07 | -7.3212E-08 | 6.294E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.157 | mm | 0.0126 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
