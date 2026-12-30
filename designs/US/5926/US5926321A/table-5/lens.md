# Eyepiece, 6 elements, 21.22 mm, f/3.54

- lens: US5926321A/table-5
- source: US5926321A
- example: Table 5, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.22
- f_number: 3.54
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Ocular optical system and ocular
image display apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 21.22 mm at
f/3.54, with a half field of 55.3 degrees.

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
| 2 | -74.88661 | 1.182315 | 1.80518 / 25.39 | element 1 |
| 3 | -77.47562 | 4.438144 | 1.88067 / 41.01 | element 2 |
| 4 | -24.25599 | 0.1969599 | air |  |
| 5 | -71.73665 | 1.340749 | 1.8081 / 22.8 | element 3, asphere |
| 6 | -911.716 | 0.198743 | air | asphere |
| 7 | 494.8345 | 1.242744 | 1.8155 / 44.54 | element 4, asphere |
| 8 | -61.62204 | 0.1995371 | air | asphere |
| 9 | 28.47602 | 17.35285 | 1.88067 / 41.01 | element 5 |
| 10 | -41.16908 | 1.199999 | 1.9525 / 20.36 | element 6 |
| 11 | 28.71935 | 8.483998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -24.30437 | -3.937811E-06 | 1.396362E-07 | 6.271357E-11 | -1.703654E-12 |
| 6 | -247994.8 | -2.10953E-05 | 7.343356E-08 | 2.774891E-10 | -1.528556E-12 |
| 7 | 584.9283 | 6.549401E-05 | 1.442423E-07 | -1.756133E-09 | 2.392617E-12 |
| 8 | -2.859731 | 1.05771E-04 | 4.927167E-08 | -1.481119E-09 | 1.95097E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.22 | mm | 0.0849 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
