# Zoom lens, 9 elements, 5.11 to 13.45 mm, f/3.42 to 4.78

- lens: US8125561B2/example-5
- source: US8125561B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 13.45
- f_number: 3.42 to 4.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zooming optical system and electronic image
pickup apparatus using the same". It has 9 elements and 7 aspheric surfaces. The focal length is
5.11 to 13.45 mm at f/3.42 to 4.78. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.42 | not given | 0.2 | 5.34 | 3.56 | 1.41 | 1.5 |
| 2 | 8.3 | 4.04 | not given | 2.86 | 2.68 | 2.31 | 1.31 | 2.85 |
| 3 | 13.45 | 4.78 | not given | 5.31 | 0.23 | 1 | 1.19 | 4.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.664 | 0.6 | 1.92286 / 20.88 | element 1 |
| 2 | 7.413 | 1.27 | air |  |
| 3 | infinity | 6.4 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.637 | 1.43 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -13.524 | d6 | air | asphere |
| 7 | -12.553 | 0.5 | 1.8061 / 40.92 | element 3 |
| 8 | 4.33 | 1.22 | 1.92286 / 20.88 | element 4 |
| 9 | 10.011 | d9 | air |  |
| 10 | 13.324 | 0.66 | 1.53071 / 55.69 | element 5, asphere |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 3.184 | 2.21 | 1.497 / 81.54 | element 6, asphere |
| 14 | -8.821 | 1.11 | air |  |
| 15 | -60.233 | 1.2 | 1.82114 / 24.06 | element 7 |
| 16 | 5.286 | d16 | air | asphere |
| 17 | -8.894 | 0.5 | 1.63493 / 23.9 | element 8, asphere |
| 18 | 57.579 | d18 | air |  |
| 19 | 101.128 | 1.39 | 1.53071 / 55.69 | element 9 |
| 20 | -8.781 | 0 | air | asphere |
| 21 | infinity | 0.2 | air |  |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -4.18 | 1.58693E-05 | -2.8722E-06 |
| 6 | 2.352 | -4.44588E-05 | 2.77528E-06 |
| 10 | -1.704 | 4.09756E-04 | -3.71664E-05 |
| 13 | -0.999 | 1.14581E-03 | -2.99752E-05 |
| 16 | 5 | 5.04987E-03 | 2.17645E-04 |
| 17 | -1.066 | -1.11979E-04 | -4.55313E-04 |
| 20 | -5 | -1.69785E-04 | -8.87397E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 13.45 | mm | 0.0538 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
