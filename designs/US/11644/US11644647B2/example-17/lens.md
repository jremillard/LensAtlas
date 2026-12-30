# Camera lens, 7 elements, 4.1 mm, f/1.667

- lens: US11644647B2/example-17
- source: US11644647B2
- example: Example 17, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 1.667
- half_field_deg: 40.041
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system having
seven lenses of various refractive powers". It has 7 elements and one aspheric surface. The focal
length is 4.1 mm at f/1.667, with a half field of 40.041 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.041 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7502 | 0.6827 | 1.544 / 56.114 | element 1, asphere |
| 2 | 7.4508 | 0.1001 | air | asphere |
| 3 | 5.377 | 0.22 | 1.661 / 20.353 | element 2, asphere |
| 4 | 2.7475 | 0.3546 | air | asphere |
| 5 | 6.4235 | 0.4429 | 1.544 / 56.114 | element 3, asphere |
| 6 | 11.4085 | 0.2358 | air | asphere |
| 7 | 9.7643 | 0.2971 | 1.544 / 56.114 | element 4, asphere |
| 8 | 21.6599 | 0.2322 | air | asphere |
| 9 | -3.7199 | 0.2363 | 1.544 / 56.114 | element 5, asphere |
| 10 | -3.8701 | 0.1 | air | asphere |
| 11 | 5.6702 | 0.5693 | 1.544 / 56.114 | element 6, asphere |
| 12 | -2.6494 | 0.3771 | air | asphere |
| 13 | -6.4349 | 0.32 | 1.544 / 56.114 | element 7, asphere |
| 14 | 1.6732 | 0.1493 | air | asphere |
| 15 | infinity | 0.11 | air |  |
| 16 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.804 | 1.56E-02 | 2.71E-02 | -3.89E-02 | 1.48E-02 | 4.72E-02 | -7.17E-02 | 3.98E-02 |
| 2 | 8.8405 | -6.55E-02 | 3.11E-02 | 1.425E-01 | -4.24E-01 | 5.691E-01 | -4.286E-01 | 1.738E-01 |
| 3 | -12.163 | -1.41E-01 | 2.14E-01 | -1.913E-01 | 1.405E-01 | -9.62E-02 | 5.77E-02 | -2.01E-02 |
| 4 | -0.4248 | -8.25E-02 | 7E-02 | 3.355E-01 | -1.1524E+00 | 1.8742E+00 | -1.6953E+00 | 8.23E-01 |
| 5 | 0 | -6.64E-02 | 6.99E-02 | -2.385E-01 | 3.963E-01 | -4.248E-01 | 2.636E-01 | -8.32E-02 |
| 6 | 0 | -8.49E-02 | 2.95E-02 | -2.43E-02 | -1.324E-01 | 2.622E-01 | -2.505E-01 | 1.282E-01 |
| 7 | 47.712 | -1.968E-01 | 1.845E-01 | -4.516E-01 | 7.265E-01 | -7.784E-01 | 4.942E-01 | -1.584E-01 |
| 8 | 85.667 | -1.837E-01 | 2.201E-01 | -4.192E-01 | 4.11E-01 | -1.856E-01 | 2.88E-02 | 3.4E-03 |
| 9 | -99 | -2.337E-01 | 7.09E-01 | -1.2742E+00 | 1.1966E+00 | -6.217E-01 | 1.784E-01 | -2.62E-02 |
| 10 | 0.797 | 2.72E-02 | 5.22E-02 | -2.244E-01 | 1.994E-01 | -7.97E-02 | 1.64E-02 | -1.7E-03 |
| 11 | -98.299 | 1.63E-01 | -2.325E-01 | 1.653E-01 | -8.32E-02 | 2.6E-02 | -4.6E-03 | 4E-04 |
| 12 | -4.1083 | 2.226E-01 | -2.311E-01 | 1.457E-01 | -6.46E-02 | 1.93E-02 | -3.5E-03 | 4E-04 |
| 13 | -0.7417 | -5.84E-02 | -1.316E-01 | 1.263E-01 | -4.68E-02 | 9.3E-03 | -1E-03 | 6E-05 |
| 14 | -1.2275 | -2.296E-01 | 1.081E-01 | -3.88E-02 | 1.05E-02 | -2E-03 | 3E-04 | -2E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -8.2E-03 | 0 |
| 2 | -2.97E-02 | 0 |
| 3 | 2.5E-03 | 0 |
| 4 | -1.654E-01 | 0 |
| 5 | 1.01E-02 | 0 |
| 6 | -2.71E-02 | 0 |
| 7 | 1.88E-02 | 0 |
| 8 | -1E-03 | 0 |
| 9 | 1.5E-03 | 0 |
| 10 | 7E-05 | 0 |
| 11 | -2E-05 | 0 |
| 12 | -1E-05 | 0 |
| 13 | -2E-06 | 0 |
| 14 | 8E-07 | -1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.0164 | printed | Table 59 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.63 | mm | 0.082 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Stop, focal length, F-number and field are from the text and Table 59 of the patent.
- The aspheric terms are printed with four decimals only. That is too coarse for the high terms:
  near the edge of the pupil and of the field the image is not sharp.
