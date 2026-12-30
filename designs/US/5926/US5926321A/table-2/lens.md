# Eyepiece, 6 elements, 20.56 mm, f/3.43

- lens: US5926321A/table-2
- source: US5926321A
- example: Table 2, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.56
- f_number: 3.43
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Ocular optical system and ocular
image display apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 20.56 mm at
f/3.43, with a half field of 55.3 degrees.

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
| 1 | infinity | 9.979119 | air |  |
| 2 | -152.34 | 1.186106 | 1.80518 / 25.4 | element 1 |
| 3 | -169.6303 | 5.560299 | 1.883 / 40.8 | element 2 |
| 4 | -25.68688 | 0.2991265 | air |  |
| 5 | -69.80249 | 1.216904 | 1.84666 / 23.78 | element 3, asphere |
| 6 | -924.489 | 0.299825 | air | asphere |
| 7 | 384.7175 | 1.199294 | 1.78831 / 47.47 | element 4, asphere |
| 8 | -54.64118 | 0.2981032 | air | asphere |
| 9 | 28.77296 | 15.89697 | 1.883 / 40.8 | element 5 |
| 10 | -44.5963 | 1.253455 | 1.9525 / 20.36 | element 6 |
| 11 | 25.10315 | 8.052665 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.348008 | -2.909788E-06 | 1.792951E-07 | -6.443225E-12 | -1.759522E-12 |
| 6 | -103403 | -1.853932E-05 | 5.253922E-08 | 2.677245E-10 | -1.376774E-12 |
| 7 | 270.7032 | 8.009155E-05 | 1.285392E-07 | -1.897323E-09 | 2.457604E-12 |
| 8 | -0.9728348 | 1.226507E-04 | 2.40981E-08 | -1.445618E-09 | 1.652577E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.56 | mm | 0.0822 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
