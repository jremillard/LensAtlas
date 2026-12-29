# Projection lens, 9 elements, 20.06 mm, f/3

- lens: US5973848A/embodiment-1-lens-table-5
- source: US5973848A
- example: Embodiment 1 lens table 5, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.06
- f_number: 3
- half_field_deg: 40.76
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 20.06 mm at f/3, with a half field of 40.76 degrees.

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
- Half field: 40.76 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.38649 | 6.5 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 165.43377 | 0.3 | air | asphere |
| 3 | 79.64856 | 2 | 1.744 / 44.9 | element 2 |
| 4 | 34.1241 | 6.02 | air |  |
| 5 | 63.80568 | 2 | 1.713 / 53.9 | element 3 |
| 6 | 41.19482 | 2.99 | air |  |
| 7 | 66.05494 | 2 | 1.56384 / 60.8 | element 4 |
| 8 | 38.54791 | 55 | air |  |
| 9 | 41.34907 | 3.5 | 1.71736 / 29.5 | element 5 |
| 10 | -1315.30505 | 3.05 | air |  |
| 11 | infinity | 25.6 | air | stop |
| 12 | -29.1936 | 2.41 | 1.78472 / 25.7 | element 6 |
| 13 | 31.93897 | 12.85 | 1.6968 / 55.5 | element 7 |
| 14 | -56.76985 | 0.5 | air |  |
| 15 | 48.11803 | 15 | 1.63854 / 55.4 | element 8 |
| 16 | -69.68377 | 0.3 | air |  |
| 17 | 88.42674 | 2.82 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 700.45438 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 9.147179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 27.099756 | 6.30158E-06 | -4.79976E-09 | 2.95832E-12 | -4.17643E-16 |
| 2 | 9.456317 | 5.99491E-06 | -7.56318E-09 | 6.8271E-12 | -2.17979E-15 |
| 17 | -29.508077 | 5.57801E-06 | -1.69219E-08 | -6.53153E-12 | 1.35063E-14 |
| 18 | 30 | 7.78203E-06 | -1.05712E-08 | -7.71268E-12 | 1.46458E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.06 | mm | 0.0802 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
