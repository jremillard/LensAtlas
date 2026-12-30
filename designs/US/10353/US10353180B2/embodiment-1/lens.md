# Miniature camera lens, 6 elements, 4.299 mm, f/2.2

- lens: US10353180B2/embodiment-1
- source: US10353180B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.299
- f_number: 2.2
- half_field_deg: 42.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ACC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.299 mm at f/2.2, with a half field of
42.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.942 | 0.452 | 1.713 / 53.87 | element 1, asphere |
| 2 | 6.155 | 0.042 | air | asphere |
| 3 | 6.196 | 0.237 | 1.7174 / 29.52 | element 2, asphere |
| 4 | 2.863 | 0.414 | air | asphere |
| 5 | 12.835 | 0.555 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -4.705 | 0.141 | air | asphere |
| 7 | -3.663 | 0.557 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -18.325 | 0.384 | air | asphere |
| 9 | 2.648 | 0.584 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -26.485 | 0.88 | air | asphere |
| 11 | -1.373 | 0.249 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -9.108 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.40131 | 5.4875E-03 | -5.7657E-03 | -1.6701E-02 | 2.4188E-03 | -7.0798E-03 | 7.1176E-03 | -1.3038E-02 |
| 2 | 14.275 | -1.3902E-01 | 1.0205E-01 | -2.6998E-02 | -3.6121E-02 | -4.8142E-03 | -5.6945E-03 | 6.7324E-03 |
| 3 | 27.15 | -1.5639E-01 | 1.9265E-01 | -5.6332E-02 | -3.5761E-02 | -2.7411E-03 | 7.3086E-03 | 6.9318E-04 |
| 4 | 5.1851 | -2.8449E-02 | 7.1515E-02 | -3.6495E-02 | 1.4796E-02 | -2.9836E-02 | 4.2749E-02 | -3.018E-02 |
| 5 | 0 | -4.4241E-02 | -2.5794E-02 | -1.6507E-02 | -2.1788E-02 | 1.9007E-02 | -2.7886E-02 | 2.041E-02 |
| 6 | -0.75641 | -6.6458E-02 | -2.6168E-02 | -7.0032E-03 | 3.1658E-03 | -9.918E-03 | 1.0345E-02 | -4.1254E-03 |
| 7 | -24.209 | -1.2874E-01 | 7.7896E-02 | -9.4005E-03 | -5.621E-05 | 1.6249E-03 | -1.73E-03 | 1.4503E-04 |
| 8 | -338.9 | -1.1592E-01 | 6.0332E-02 | -1.2046E-03 | -2.1949E-03 | -3.5337E-04 | 1.0696E-04 | 4.7125E-06 |
| 9 | -1.906 | -5.6562E-02 | 2.1902E-03 | -2.8326E-04 | -9.1489E-04 | 5.9179E-04 | -1.9261E-04 | 2.1857E-05 |
| 10 | -111.44 | 4.4936E-02 | -3.2135E-02 | 8.8983E-03 | -1.5651E-03 | 1.7755E-04 | -1.5672E-05 | 8.9567E-07 |
| 11 | -1.6626 | 2.2016E-02 | -1.5672E-02 | 5.8251E-03 | -9.8872E-04 | 8.987E-05 | -4.2233E-06 | 7.554E-08 |
| 12 | -44.839 | 5.3995E-03 | -8.249E-03 | 2.6601E-03 | -5.1119E-04 | 5.2692E-05 | -2.6701E-06 | 5.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.299 | mm | 0.0172 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 42.28 deg | 3.928 | mm | 0.118 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
