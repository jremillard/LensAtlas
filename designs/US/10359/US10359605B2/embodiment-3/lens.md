# Miniature camera lens, 7 elements, 3.963 mm, f/2.05

- lens: US10359605B2/embodiment-3
- source: US10359605B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.963
- f_number: 2.05
- half_field_deg: 37.495
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.963 mm at f/2.05, with a half field of
37.495 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.485 | 0.18 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 7.316 | 0.13 | air | asphere |
| 3 | 2.29 | 0.598 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 86.062 | 0.08 | air | asphere |
| 5 | 2.429 | 0.304 | 1.7992 / 24.62 | element 3, asphere |
| 6 | 2.575 | 0.568 | air | asphere |
| 7 | 9.217 | 0.405 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 4.414 | 0.351 | air | asphere |
| 9 | -6.634 | 1.049 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -1.099 | 0.02 | air | asphere |
| 11 | 7.706 | 0.217 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 5.031 | 0.1 | air | asphere |
| 13 | 5.89 | 0.605 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 1.147 | 1 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.066 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3285.4 | -1.5513E-02 | 9.8318E-04 | 3.8499E-03 | 6.8767E-03 | -5.9515E-03 | 1.2455E-03 | 0 |
| 2 | -4.6779 | -2.0156E-02 | 6.8194E-03 | 1.2429E-02 | 4.5689E-03 | -5.5578E-03 | 2.1575E-03 | 0 |
| 3 | -2.4989 | -4.1647E-03 | -2.5426E-03 | -1.0662E-02 | -4.7812E-04 | 8.9915E-03 | -5.2228E-03 | 0 |
| 4 | -997710000000000000000000000000000000000 | -5.3277E-02 | -1.4026E-02 | -4.86E-03 | -1.4766E-03 | 7.4804E-03 | -1.646E-03 | -1.5531E-03 |
| 5 | 0 | -4.5324E-03 | 7.12E-03 | -5.228E-04 | -1.7332E-03 | 4.1227E-03 | 8.3072E-04 | -5.2131E-04 |
| 6 | 0 | 1.3026E-02 | 4.0094E-03 | 1.4673E-03 | -3.4821E-04 | -3.0635E-03 | 3.22E-03 | 5.8396E-04 |
| 7 | -10.364 | -1.156E-01 | -4.9697E-03 | -2.9339E-02 | 1.2513E-02 | 6.2956E-03 | -4.0129E-03 | -1.4009E-03 |
| 8 | 7.9476 | -7.9215E-02 | -5.5014E-03 | 1.1641E-03 | -4.2033E-04 | 2.6648E-04 | 0 | 0 |
| 9 | 6.2956 | 9.9011E-04 | 1.6818E-02 | -8.3531E-03 | -5.5426E-05 | 5.059E-04 | 0 | 0 |
| 10 | -3.3771 | -6.2429E-02 | 1.8485E-02 | -2.2042E-03 | 3.1241E-04 | 0 | 0 | 0 |
| 11 | 6.9952 | -2.4655E-02 | 1.615E-03 | 8.7073E-05 | -1.5856E-05 | 0 | 0 | 0 |
| 12 | -1.0061 | -1.6848E-03 | -1.7912E-04 | -2.1847E-05 | -2.6872E-06 | 0 | 0 | 0 |
| 13 | -1.1023 | -7.8307E-04 | -1.5871E-04 | -6.3647E-06 | 1.4272E-06 | 0 | 0 | 0 |
| 14 | -5.1012 | -1.1451E-02 | 1.9115E-03 | -2.0204E-04 | 8.7954E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.963 | mm | 0.0159 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent. The table gives 3.975 mm with the d line indices; the printed 3.963 mm fits light of about
  550 nm, for which the index is higher, and the printed focal lengths of the lenses differ in the
  same way.
