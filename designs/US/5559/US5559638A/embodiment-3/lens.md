# Camera lens, 10 elements, 28.35 mm, f/2.03

- lens: US5559638A/embodiment-3
- source: US5559638A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 28.35
- f_number: 2.03
- half_field_deg: 37.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system #6". It has 10
elements and 2 aspheric surfaces. The focal length is 28.35 mm at f/2.03, with a half field of 37.95
degrees. The table gives it focused at infinity and at one near distance, to a magnification of
-0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.955 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d4 | d11 | d19 |
|---|---|---|---|---|
| 1 | infinity | 2.325 | 1.824 | 36.979415 |
| 2 | 150.6 | 0.543 | 0.547 | 42.185613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.7486 | 2.0612 | 1.816 / 46.62 | element 1 |
| 2 | 21.6395 | 8.881 | air |  |
| 3 | 93.1872 | 3.7731 | 1.80518 / 25.43 | element 2 |
| 4 | -245.6779 | d4 | air |  |
| 5 | 80.3218 | 1.6552 | 1.60311 / 60.7 | element 3 |
| 6 | 25.5832 | 6.5382 | air |  |
| 7 | -75.5025 | 1.6914 | 1.59551 / 39.21 | element 4, asphere |
| 8 | 56.713 | 0.15 | air |  |
| 9 | 31.5499 | 7.175 | 1.83481 / 42.72 | element 5 |
| 10 | -32.1637 | 1.6819 | 1.7552 / 27.51 | element 6 |
| 11 | -94.4425 | d11 | air |  |
| 12 | 25.9405 | 2.9364 | 1.7725 / 49.66 | element 7 |
| 13 | 46.4368 | 6.9646 | air |  |
| 14 | infinity | 5.3095 | air | stop |
| 15 | -18.8378 | 1.7419 | 1.7552 / 27.51 | element 8 |
| 16 | 53.8952 | 3.9452 | 1.6779 / 55.33 | element 9 |
| 17 | -46.0711 | 1.7874 | air | asphere |
| 18 | -914.6193 | 5.7503 | 1.7725 / 49.66 | element 10 |
| 19 | -22.5627 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.5953E-06 | 9.9991E-09 | -2.0837E-11 | 1.7491E-13 |
| 17 | 0 | 2.9966E-05 | 4.0779E-08 | -5.8636E-11 | -3.0654E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.35 | mm | 0.113 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 11 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints neither the object distance nor the image distance of the near setting. Both
  were calculated from the printed magnification of -1/5.6.
