# Projection lens, 11 elements, 52.47 mm, f/2.8

- lens: US5099361A/embodiment-3
- source: US5099361A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 52.47
- f_number: 2.8
- half_field_deg: 33.8
- magnification: -0.0582
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 11 elements and 5 aspheric surfaces. The focal
length is 52.47 mm at f/2.8, with a half field of 33.8 degrees. It is used at a magnification of
-0.0582.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 849.8208 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.8 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.519 | 8.4 | 1.51825 / 63.8 | element 1, asphere |
| 2 | -6939.731 | 5.18 | air |  |
| 3 | 49.137 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 29.177 | 9.37 | air | asphere |
| 5 | 608.86 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 28.525 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -49.674 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 298.959 | 6.11 | air | asphere |
| 18 | -275.028 | 10.7 | 1.68083 / 55.1 | element 10, asphere |
| 19 | -56.037 | 0.25 | air |  |
| 20 | 341.327 | 11.05 | 1.77622 / 49.4 | element 11, asphere |
| 21 | -103.83 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 |  |
| 23 | infinity | 0.07687786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.02749912 | 2.548179E-08 | -2.056712E-11 | -4.319405E-15 | 8.811238E-19 |
| 4 | 0.03668809 | 1.536691E-07 | -1.142634E-11 | 8.573753E-13 | 2.158643E-16 |
| 17 | 26.37872 | 1.858271E-07 | 1.334531E-11 | 2.612238E-14 | 9.178511E-18 |
| 18 | 5.903051 | -2.47213E-07 | 1.460313E-10 | 3.400976E-14 | 3.706282E-18 |
| 20 | -0.9201606 | -1.022347E-07 | 7.465995E-11 | 1.567219E-14 | 1.032802E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.47 | mm | 0.21 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the projection magnification 17.19 and counts from the screen. Here it is
  1/-17.19. The object distance and the last thickness are calculated from it.
