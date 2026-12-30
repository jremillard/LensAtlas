# Camera lens, 6 elements, 16.57 mm, f/2.3

- lens: US12823948B2/embodiment-13
- source: US12823948B2
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.57
- f_number: 2.3
- half_field_deg: 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 12 aspheric surfaces. The focal length is 16.57 mm at f/2.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 9.041 | 1.3 | 1.536 / 55.7 | element 1, asphere |
| 3 | 13.746 | 1.15 | air | asphere |
| 4 | infinity | 3.2 | 1.931 / 20.9 |  |
| 5 | infinity | 3.2 | 1.931 / 20.9 |  |
| 6 | infinity | 3.3 | air |  |
| 7 | 4.109 | 1.981 | 1.536 / 55.7 | element 2, asphere |
| 8 | -11.432 | 0.1 | air | asphere |
| 9 | -11.616 | 0.896 | 1.619 / 25.9 | element 3, asphere |
| 10 | 4.165 | 1.681 | air | asphere |
| 11 | -41.234 | 0.4 | 1.546 / 56.3 | element 4, asphere |
| 12 | -26.956 | 0.108 | air | asphere |
| 13 | -17.051 | 1.065 | 1.667 / 20.4 | element 5, asphere |
| 14 | -4.103 | 0.753 | air | asphere |
| 15 | -44.177 | 0.66 | 1.644 / 23.5 | element 6, asphere |
| 16 | 6.624 | 4.234 | air | asphere |
| 17 | infinity | 0.21 | 1.518 / 64.2 |  |
| 18 | infinity | 1.011 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.63 | 2.51E-03 | -4.07E-04 | 1.07E-04 | -1.89E-05 | 2.22E-06 | -1.72E-07 | 8.56E-09 |
| 3 | 5.01 | 1.19E-03 | -5.35E-04 | 1.84E-04 | -4E-05 | 5.84E-06 | -5.65E-07 | 3.48E-08 |
| 7 | 0.795 | -8.82E-04 | 4.1E-04 | -6.22E-04 | 3.57E-04 | -1.21E-04 | 2.49E-05 | -3.09E-06 |
| 8 | -0.0337 | 6.01E-03 | -1.25E-03 | 2.16E-04 | -4.93E-05 | 1.4E-05 | -3.17E-06 | 4.54E-07 |
| 9 | 3.42 | -3.43E-04 | 1.95E-04 | 2.3E-05 | -2.32E-06 | 0 | 0 | 0 |
| 10 | -0.931 | -3.76E-03 | 3.08E-04 | 8.6E-04 | -1.74E-04 | -1.17E-04 | 8.35E-05 | -2.22E-05 |
| 11 | -99 | -2.97E-03 | -6.88E-06 | 1.93E-04 | -5.1E-05 | -3.83E-06 | 5.49E-07 | 1.01E-08 |
| 12 | 79 | 4.06E-03 | -6.93E-05 | -1.55E-04 | -1.42E-05 | 1.17E-06 | 2.06E-07 | -1.88E-08 |
| 13 | -62.1 | 6.51E-03 | 9.63E-04 | -1.53E-03 | 4.29E-04 | -5.74E-05 | 4.35E-06 | -1.91E-07 |
| 14 | -1.89 | 8.11E-03 | 8.17E-04 | -2.56E-03 | 1.11E-03 | -2.61E-04 | 3.74E-05 | -3.21E-06 |
| 15 | -0.0000153 | -2.71E-03 | -6.44E-03 | 9.81E-03 | -1.47E-02 | 1.37E-02 | -8.23E-03 | 3.37E-03 |
| 16 | -1.74 | -1.34E-02 | -1.59E-03 | 1.69E-03 | -1.03E-03 | 3.36E-04 | 3.68E-05 | -8.96E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.46E-10 | 3.13E-12 |
| 3 | -1.23E-09 | 1.88E-11 |
| 7 | 2.12E-07 | -6.26E-09 |
| 8 | -3.65E-08 | 1.21E-09 |
| 10 | 2.78E-06 | -1.37E-07 |
| 11 | 8.85E-10 | 2.62E-13 |
| 12 | -8.3E-11 | -4.18E-12 |
| 13 | 4.62E-09 | -4.74E-11 |
| 14 | 1.49E-07 | -2.86E-09 |
| 15 | -9.62E-04 | 1.92E-04 |
| 16 | 4.38E-05 | -1.23E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.57 | mm | 0.0663 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A14 of surface 15 as "-.23E-03", a digit is lost. The neighboring terms and the
  sister embodiments point to about -8E-03, so -8.23E-03 is used.
