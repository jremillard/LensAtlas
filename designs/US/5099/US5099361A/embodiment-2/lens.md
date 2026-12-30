# Projection lens, 12 elements, 49.82 mm, f/2.8

- lens: US5099361A/embodiment-2
- source: US5099361A
- example: Embodiment 2 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.82
- f_number: 2.8
- half_field_deg: 36.2
- magnification: -0.05903
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 12 elements and 4 aspheric surfaces. The focal
length is 49.82 mm at f/2.8, with a half field of 36.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800.3727 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.034 | 11 | 1.49384 / 57.4 | element 1, asphere |
| 2 | 466.78 | 5 | air | asphere |
| 3 | 73.295 | 2 | 1.49384 / 57.4 | element 2, asphere |
| 4 | 26.295 | 11 | air | asphere |
| 5 | 121.495 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 29.715 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 36.89 | air |  |
| 16 | -62.109 | 2.66 | 1.61075 / 40 | element 9 |
| 17 | 213.114 | 7.8 | air |  |
| 18 | 847.406 | 10.3 | 1.68083 / 55.1 | element 10 |
| 19 | -95.951 | 0.63 | air |  |
| 20 | 121.641 | 10.45 | 1.77622 / 49.4 | element 11 |
| 21 | -255.505 | 4.5 | air |  |
| 22 | infinity | 41.1 | 1.51825 / 63.8 | element 12 |
| 23 | infinity | -0.7021814 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.655275 | 6.26082E-08 | -1.44786E-11 | -1.09334E-15 |
| 2 | 36.7907 | 0 | 0 | 0 |
| 3 | 0.440304 | 1.26898E-08 | 6.34832E-12 | 9.28375E-15 |
| 4 | -0.0241861 | 1.66124E-07 | 4.34466E-10 | 5.61828E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.82 | mm | 0.199 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no stop. It says that the lens is telecentric on the side of the picture and that
  the rear group has its front focal point near the exit pupil of the front group. That is so with
  the stop near surfaces 8 to 10, and only there rays pass the lens over the whole field.
- The patent prints the projection magnification 16.94 and counts from the screen. Here it is
  1/-16.94. The object distance and the last thickness are calculated from it.
- The text of the patent prints d15 = 35.89, the number of embodiment 1. It is 36.89: only then the
  printed focal length and the printed ratio d15/f = 0.74 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
