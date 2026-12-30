# Zoom lens, 9 elements, 18.6 to 53.18 mm, f/3.65 to 5.88

- lens: US7869135B2/example-3
- source: US7869135B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 53.18
- f_number: 3.65 to 5.88
- half_field_deg: 36.3 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 9 elements and 2 aspheric surfaces. The focal length is 18.6 to 53.18 mm at f/3.65
to 5.88, with a half field of 36.3 to 14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.65 | 36.3 | 34.55 | 0 | 1.8 | 34.676282 |
| 2 | 32.61 | 4.54 | 22.75 | 12.64 | 6.5 | 5.67 | 34.679728 |
| 3 | 53.18 | 5.88 | 14.4 | 1.39 | 16.04 | 11.35 | 34.700077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.689 | 1.5 | 1.712995 / 53.9 | element 1 |
| 2 | 14.816 | 7.04 | air |  |
| 3 | 65.774 | 2 | 1.6 / 48 | element 2, asphere |
| 4 | 16.529 | 3.19 | air | asphere |
| 5 | 20.857 | 3.3 | 1.84666 / 23.9 | element 3 |
| 6 | 34.676 | d6 | air |  |
| 7 | 38.803 | 2.3 | 1.517417 / 52.4 | element 4 |
| 8 | -76.071 | 0.8 | air |  |
| 9 | infinity | 0.69 | air | stop |
| 10 | 17.832 | 3 | 1.571351 / 53 | element 5 |
| 11 | -235.971 | 0.42 | air |  |
| 12 | -43.579 | 6.95 | 1.717362 / 29.5 | element 6 |
| 13 | 16.69 | 0.76 | air |  |
| 14 | 31.649 | 2.6 | 1.568832 / 56.4 | element 7 |
| 15 | -22.518 | d15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -27.137 | 1 | 1.603112 / 60.6 | element 8 |
| 18 | 38.796 | 0.5 | air |  |
| 19 | 168.825 | 3.3 | 1.622992 / 58.2 | element 9 |
| 20 | -22.295 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.12756E-06 | -8.14594E-08 | 8.25107E-10 | -1.72829E-12 |
| 4 | 0 | -3.08638E-05 | -1.98356E-07 | 1.37381E-09 | -5.19629E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 32.61 | mm | 0.13 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.18 | mm | 0.213 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
