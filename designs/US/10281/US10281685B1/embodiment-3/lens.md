# Miniature camera lens, 6 elements, 4.711 mm, f/2.2

- lens: US10281685B1/embodiment-3
- source: US10281685B1
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.711
- f_number: 2.2
- half_field_deg: 39.565
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.711 mm at f/2.2, with a half field of
39.565 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.565 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.716 | 0.635 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 39.446 | 0.053 | air | asphere |
| 3 | 17.168 | 0.199 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.799 | 0.593 | air | asphere |
| 5 | 10.577 | 0.162 | 1.741 / 52.64 | element 3, asphere |
| 6 | 15.193 | 0.284 | air | asphere |
| 7 | -5.699 | 0.41 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -12.975 | 0.39 | air | asphere |
| 9 | 3.319 | 0.699 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -9.833 | 0.727 | air | asphere |
| 11 | -1.278 | 0.25 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -6.484 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2228 | 5.4457E-03 | 7.9018E-03 | -2.5397E-02 | 9.4528E-04 | 3.4899E-03 | 1.6927E-02 | -1.8501E-02 |
| 2 | 195.5 | -1.0277E-01 | 1.1946E-01 | -3.4944E-02 | -5.0059E-02 | 1.9003E-03 | 1.5806E-02 | -5.006E-03 |
| 3 | 110.48 | -1.4521E-01 | 2.2031E-01 | -6.0243E-02 | -4.8491E-02 | -6.8946E-03 | 1.5236E-02 | 4.5801E-03 |
| 4 | 4.7988 | -6.7945E-02 | 1.1603E-01 | -2.5695E-02 | 6.2754E-05 | -4.0484E-02 | 4.5503E-02 | -1.657E-02 |
| 5 | 0 | -1.2894E-01 | -2.8498E-02 | 7.6384E-03 | -6.9128E-03 | 5.1556E-02 | -1.1059E-03 | -1.4933E-02 |
| 6 | -341.14 | -8.9894E-02 | -4.1542E-02 | 1.481E-02 | 2.9427E-02 | -3.1074E-03 | 4.9124E-03 | -3.5854E-03 |
| 7 | -86.909 | -9.7454E-02 | 7.2418E-02 | -1.6823E-02 | -2.1549E-03 | 2.1069E-03 | -1.25E-03 | 2.5166E-05 |
| 8 | -26.24 | -1.1431E-01 | 6.0856E-02 | -2.6837E-03 | -2.5444E-03 | -3.4279E-04 | 1.357E-04 | 6.9818E-06 |
| 9 | -2.5695 | -7.7745E-02 | 2.9859E-03 | 4.6076E-04 | -1.0019E-03 | 5.8278E-04 | -1.8742E-04 | 2.4274E-05 |
| 10 | 0 | 2.1544E-02 | -2.9438E-02 | 8.7915E-03 | -1.5407E-03 | 1.7936E-04 | -1.5105E-05 | 3.2294E-07 |
| 11 | -1.8552 | 2.1532E-02 | -1.5728E-02 | 5.8116E-03 | -9.9056E-04 | 8.9649E-05 | -4.2295E-06 | 8.394E-08 |
| 12 | -11.817 | 6.3914E-03 | -8.1874E-03 | 2.6454E-03 | -5.1322E-04 | 5.257E-05 | -2.6641E-06 | 6.0135E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.711 | mm | 0.0188 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
