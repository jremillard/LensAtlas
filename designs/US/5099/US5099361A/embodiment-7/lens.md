# Projection lens, 12 elements, 49.98 mm, f/2.8

- lens: US5099361A/embodiment-7
- source: US5099361A
- example: Embodiment 7 in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 49.98
- f_number: 2.8
- half_field_deg: 34.2
- magnification: -0.05528
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projection television system using the same". It has 12 elements and 3 aspheric surfaces. The focal
length is 49.98 mm at f/2.8, with a half field of 34.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 849.9586 from surface 1.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.304 | 8.4 | 1.51825 / 63.8 | element 1 |
| 2 | 419.135 | 5.18 | air |  |
| 3 | 71.654 | 6 | 1.51825 / 63.8 | element 2 |
| 4 | 34.797 | 7.04 | air |  |
| 5 | 373.1 | 2.21 | 1.52555 / 50.5 | element 3 |
| 6 | 27.138 | 18.76 | air |  |
| 7 | 74.902 | 17.33 | 1.85503 / 23.7 | element 4 |
| 8 | -372.104 | 6.68 | air |  |
| 9 | 271.686 | 17.77 | 1.79013 / 43.9 | element 5 |
| 10 | -25.786 | 2 | 1.76169 / 27.3 | element 6 |
| 11 | 74.081 | 4.62 | air |  |
| 12 | -81.511 | 4.5 | 1.77622 / 49.4 | element 7 |
| 13 | -43.199 | 1.49 | air |  |
| 14 | 204.097 | 4.11 | 1.79196 / 47.1 | element 8 |
| 15 | -122.218 | 33.6 | air |  |
| 16 | -47.158 | 2.66 | 1.62059 / 36.4 | element 9 |
| 17 | 234.453 | 6.11 | air | asphere |
| 18 | -282.754 | 10.7 | 1.68083 / 55.1 | element 10, asphere |
| 19 | -50.375 | 0.25 | air |  |
| 20 | 387.424 | 11.05 | 1.77622 / 49.4 | element 11, asphere |
| 21 | -89.653 | 6.7 | air |  |
| 22 | infinity | 43.3 | 1.51825 / 63.8 | element 12 |
| 23 | infinity | 0.09213272 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 30.64228 | 3.424168E-07 | 1.524318E-12 | 2.578158E-15 | -1.657459E-17 |
| 18 | -15.40423 | -1.423166E-07 | 2.421751E-10 | 9.010286E-14 | 6.174771E-17 |
| 20 | -102.3903 | -2.301108E-07 | 1.076672E-10 | -1.514403E-15 | -3.385086E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.98 | mm | 0.2 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no stop. It says that the lens is telecentric on the side of the picture and that
  the rear group has its front focal point near the exit pupil of the front group. That is so with
  the stop near surfaces 8 to 10, and only there rays pass the lens over the whole field.
- The patent prints the projection magnification 18.09 and counts from the screen. Here it is
  1/-18.09. The object distance and the last thickness are calculated from it.
- The text of the patent leaves out the index of element 9. It is 1.62059, as for the same glass
  (Abbe number 36.4) in embodiments 5 and 8; the printed focal length then follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
