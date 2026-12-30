# Miniature camera lens, 6 elements, 6.45 mm, f/1.89

- lens: US9207431B2/embodiment-1
- source: US9207431B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- f_number: 1.89
- half_field_deg: 35.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 9 aspheric surfaces. The focal
length is 6.45 mm at f/1.89.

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
- Half field: 35.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.048 | 1.229 | 1.544 / 56.09 | element 1, asphere |
| 2 | -47.254 | 0.156 | air | stop, asphere |
| 3 | 5.723 | 0.505 | 1.643 / 22.4 | element 2, asphere |
| 4 | 2.863 | 0.494 | air | asphere |
| 5 | -100 | 0.59 | 1.544 / 56.09 | element 3, asphere |
| 6 | -5.666 | 0.308 | air | asphere |
| 7 | -3.961 | 0.55 | 1.636 / 23.9 | element 4 |
| 8 | -5.618 | 0.199 | air |  |
| 9 | -7.221 | 1.665 | 1.544 / 56.09 | element 5 |
| 10 | -1.615 | 0.05 | air | asphere |
| 11 | -172.506 | 1.001 | 1.544 / 56.09 | element 6, asphere |
| 12 | 1.563 | 1 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.0791 | -1.6E-04 | -5.18E-04 | 3.34E-04 | -1.32E-04 | 0 | 0 |
| 2 | -99 | -8.7E-03 | 6.14E-03 | -1.85E-03 | -1.44E-04 | 6.65E-05 | 0 |
| 3 | -8.8 | -2.75E-02 | 1.68E-02 | -5.55E-03 | 3.51E-04 | 1.01E-04 | 0 |
| 4 | 0 | -3.43E-02 | 1.6E-02 | -5.52E-03 | 7.17E-04 | 0 | 0 |
| 5 | 99 | -1.33E-02 | 3.12E-03 | 1.46E-03 | -3.14E-04 | 0 | 0 |
| 6 | -0.411 | -7.45E-03 | 4.41E-03 | -1.23E-04 | 2.37E-04 | 0 | 0 |
| 10 | -4.73 | -1.63E-02 | 3.79E-03 | -6.67E-04 | 8.14E-05 | -3.81E-06 | 0 |
| 11 | -99 | -1.8E-02 | 1.38E-03 | 4.7E-05 | -5.26E-06 | -4.5E-08 | 7.44E-09 |
| 12 | -6.35 | -1.18E-02 | 1.38E-03 | -1.38E-04 | 9.07E-06 | -3.74E-07 | 7.36E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The half field is from Table 13 of the patent, which lists all five embodiments.
