# Eyepiece, 6 elements, 21.19 mm, f/3.58

- lens: US5926321A/table-4
- source: US5926321A
- example: Table 4, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.19
- f_number: 3.58
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Ocular optical system and ocular
image display apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 21.19 mm at
f/3.58, with a half field of 55.3 degrees.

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
- Half field: 55.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | -66.38709 | 1.181056 | 1.84666 / 23.78 | element 1 |
| 3 | -87.12748 | 4.872591 | 1.88067 / 41.01 | element 2 |
| 4 | -23.58734 | 0.1997949 | air |  |
| 5 | -81.32221 | 1.2532 | 1.84666 / 23.83 | element 3, asphere |
| 6 | -1026.751 | 0.1964757 | air | asphere |
| 7 | 499.0782 | 1.29165 | 1.816 / 46.57 | element 4, asphere |
| 8 | -62.94417 | 0.1969382 | air | asphere |
| 9 | 28.96059 | 16.88361 | 1.883 / 40.8 | element 5 |
| 10 | -44.28579 | 1.260425 | 1.92286 / 20.88 | element 6 |
| 11 | 27.88903 | 8.843154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -23.67701 | -4.2937E-06 | 1.188588E-07 | 6.350464E-11 | -1.612995E-12 |
| 6 | -348761.3 | -2.130919E-05 | 6.640323E-08 | 2.901398E-10 | -1.584292E-12 |
| 7 | 612.7471 | 5.684473E-05 | 1.589315E-07 | -1.886907E-09 | 2.727891E-12 |
| 8 | -3.123111 | 9.579332E-05 | 5.536085E-08 | -1.591694E-09 | 2.295459E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.19 | mm | 0.0848 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
