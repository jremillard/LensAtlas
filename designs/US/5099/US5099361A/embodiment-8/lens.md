# Projection lens, 12 elements, 50.09 mm, f/2.8

- lens: US5099361A/embodiment-8
- source: US5099361A
- example: Embodiment 8 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 50.09
- f_number: 2.8
- half_field_deg: 34.1
- magnification: -0.05528
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 12 elements and 2 aspheric surfaces. The focal
length is 50.09 mm at f/2.8, with a half field of 34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 850.16 from surface 1.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.392 | 8.4 | 1.51825 / 63.8 | element 1, asphere |
| 2 | 203.275 | 5.18 | air |  |
| 3 | 39.627 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 24.889 | 12.47 | air |  |
| 5 | 566.809 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 29.209 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -49.808 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 275.553 | 6.11 | air | asphere |
| 18 | -519.026 | 10.7 | 1.68083 / 55.1 | element 10 |
| 19 | -60.159 | 0.25 | air |  |
| 20 | 250.814 | 11.05 | 1.77622 / 49.4 | element 11 |
| 21 | -108.683 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 | element 12 |
| 23 | infinity | 0.04157505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.9525501 | 2.216984E-07 | -4.500812E-11 | 1.270679E-14 | -2.481052E-18 |
| 17 | 31.54613 | 5.889586E-07 | -5.654111E-10 | 5.498361E-14 | 2.77564E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.09 | mm | 0.2 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no stop. It says that the lens is telecentric on the side of the picture and that
  the rear group has its front focal point near the exit pupil of the front group. That is so with
  the stop near surfaces 8 to 10, and only there rays pass the lens over the whole field.
- The patent prints the projection magnification 18.09 and counts from the screen. Here it is
  1/-18.09. The object distance and the last thickness are calculated from it.
- The text of the patent prints d15 = 35.89, the number of embodiment 1. It is 33.60 as in
  embodiments 4 to 7: only then the printed focal length and the printed ratio d15/f = 0.67 follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
