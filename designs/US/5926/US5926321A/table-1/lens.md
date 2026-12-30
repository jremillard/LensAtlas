# Eyepiece, 6 elements, 20.34 mm, f/3.39

- lens: US5926321A/table-1
- source: US5926321A
- example: Table 1, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.34
- f_number: 3.39
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Ocular optical system and ocular
image display apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 20.34 mm at
f/3.39, with a half field of 55.3 degrees.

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
| 1 | infinity | 10.39113 | air |  |
| 2 | -208.7158 | 1.199669 | 1.84666 / 23.8 | element 1 |
| 3 | -118.2313 | 5.233134 | 1.883 / 40.8 | element 2 |
| 4 | -26.51666 | 0.2989844 | air |  |
| 5 | -75.38358 | 1.16401 | 1.92286 / 20.88 | element 3, asphere |
| 6 | -942.2735 | 0.2999439 | air | asphere |
| 7 | 355.1 | 1.400586 | 1.8155 / 44.54 | element 4, asphere |
| 8 | -51.31939 | 0.2978106 | air | asphere |
| 9 | 29.42538 | 14.87237 | 1.88067 / 41.01 | element 5 |
| 10 | -49.11078 | 2.006771 | 1.9525 / 20.36 | element 6 |
| 11 | 24.54793 | 7.880092 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 3.441909 | -3.180804E-06 | 1.753093E-07 | -7.02822E-12 | -1.691404E-12 |
| 6 | -111184.3 | -1.82769E-05 | 5.589404E-08 | 2.608762E-10 | -1.370104E-12 |
| 7 | 290.0141 | 7.884213E-05 | 1.215767E-07 | -1.897368E-09 | 2.423454E-12 |
| 8 | -1.460662 | 1.203769E-04 | 3.057535E-08 | -1.494202E-09 | 1.6902E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.34 | mm | 0.0814 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
