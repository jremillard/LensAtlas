# Projection lens, 9 elements, 20.1 mm, f/3

- lens: US5973848A/embodiment-1
- source: US5973848A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: 3
- half_field_deg: 40.73
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 20.1 mm at f/3, with a half field of 40.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.73 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.25448 | 6.51 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 125.88423 | 0.3 | air | asphere |
| 3 | 81.93874 | 2 | 1.6968 / 55.5 | element 2 |
| 4 | 33.52539 | 8.41 | air |  |
| 5 | 100.54363 | 2 | 1.61293 / 37 | element 3 |
| 6 | 51.76156 | 0.3 | air |  |
| 7 | 54.34585 | 2 | 1.63854 / 55.4 | element 4 |
| 8 | 36.99495 | 55 | air |  |
| 9 | 42.95287 | 5 | 1.80518 / 25.5 | element 5 |
| 10 | 357.98313 | 0.3 | air |  |
| 11 | infinity | 25.96 | air | stop |
| 12 | -34.07663 | 2 | 1.80518 / 25.5 | element 6 |
| 13 | 30.20282 | 12.58 | 1.713 / 53.9 | element 7 |
| 14 | -67.53304 | 0.5 | air |  |
| 15 | 50.9684 | 15 | 1.6968 / 55.5 | element 8 |
| 16 | -71.79149 | 0.3 | air |  |
| 17 | 81.3139 | 3.62 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 410.23742 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 9.149712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 13.885892 | 5.21648E-06 | -3.9818E-09 | 2.35195E-12 | -2.44395E-16 |
| 2 | -0.237274 | 4.99628E-06 | -6.54919E-09 | 6.18932E-12 | -1.94218E-15 |
| 17 | -30 | 4.38037E-06 | -1.68442E-08 | -1.56713E-12 | 1.08017E-14 |
| 18 | 30 | 4.98639E-06 | -6.74091E-09 | -9.09031E-12 | 1.59715E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
