# Miniature camera lens, 8 elements, 8.79 mm, f/2.88

- lens: US12256135B2/example-7
- source: US12256135B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.79
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus having the same". It has 8 elements and 8 aspheric surfaces. The focal length is 8.79 mm
at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3586.364 | 0.5 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 3.305 | 0.4 | air | asphere |
| 3 | 6.805 | 1.15 | 1.72916 / 54.7 | element 2 |
| 4 | -20.438 | 0.41 | air |  |
| 5 | infinity | 0.92 | air | stop |
| 6 | 6.513 | 1.36 | 1.755 / 52.3 | element 3 |
| 7 | -6.331 | 0.11 | air |  |
| 8 | -8.195 | 1.51 | 1.65844 / 50.9 | element 4 |
| 9 | -3.404 | 0.5 | 1.738 / 32.3 | element 5 |
| 10 | 13.112 | 1.15 | air |  |
| 11 | -10.477 | 0.56 | 1.535 / 56 | element 6, asphere |
| 12 | -12.314 | 0.82 | air | asphere |
| 13 | -4.165 | 1.53 | 1.535 / 56 | element 7, asphere |
| 14 | -4.049 | 0.18 | air | asphere |
| 15 | 4.151 | 1.87 | 1.535 / 56 | element 8, asphere |
| 16 | 4.59 | 4.082745 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.16093E-03 | -1.58804E-02 | 4.71244E-03 | 2.24199E-03 | -1.32163E-03 | 1.83096E-04 | 0 |
| 2 | 0.472161 | -5.29217E-03 | -1.76482E-02 | 3.5919E-03 | 1.39866E-03 | -4.59994E-04 | -9.37739E-05 | 0 |
| 11 | 0 | 0 | -1.05979E-02 | 0 | -2.7892E-04 | 0 | 1.32419E-04 | 0 |
| 12 | 0 | 0 | -5.08433E-03 | 0 | -3.11798E-04 | 0 | 1.12668E-04 | 0 |
| 13 | -12.2936 | -8.89814E-03 | 9.8845E-03 | -5.23719E-03 | 2.44515E-03 | -6.59829E-04 | 8.11852E-05 | 0 |
| 14 | -1.3411 | -3.16936E-03 | -1.16917E-04 | 3.22415E-03 | -1.54999E-03 | 3.73888E-04 | -3.18547E-05 | 0 |
| 15 | -1.12242 | 4.45348E-03 | -2.35753E-02 | 1.17935E-02 | -4.14295E-03 | 1.01655E-03 | -1.53627E-04 | 1.2655E-05 |
| 16 | -0.608828 | 5.03772E-03 | -1.822E-02 | 6.01578E-03 | -1.43596E-03 | 2.59656E-04 | -3.10115E-05 | 2.01631E-06 |

| surface | A10 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 11 | -5.02271E-06 |
| 12 | -4.13907E-06 |
| 13 | -7.20367E-07 |
| 14 | -6.97583E-08 |
| 15 | -4.33086E-07 |
| 16 | -5.37345E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.79 | mm | 0.0352 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.07 | mm | 0.0163 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
