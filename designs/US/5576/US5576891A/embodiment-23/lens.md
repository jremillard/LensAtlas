# Zoom lens, 7 elements, 39.161 to 102.027 mm, f/4.6 to 9.1

- lens: US5576891A/embodiment-23
- source: US5576891A
- example: Embodiment 23 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.161 to 102.027
- f_number: 4.6 to 9.1
- half_field_deg: 28.2 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
3 aspheric surfaces. The focal length is 39.161 to 102.027 mm at f/4.6 to 9.1, with a half field of
28.2 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.161 | 4.6 | 28.2 | 15.51 | 7.423192 |
| 2 | 63.195 | not given | not given | 7.48 | 30.41558 |
| 3 | 102.027 | 9.1 | 11.9 | 2.5 | 67.56539 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.871 | 1.94 | 1.58144 / 40.89 | element 1 |
| 2 | 46.71 | 2.12 | air |  |
| 3 | -16.292 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 20.761 | 0.1 | air |  |
| 5 | 19.169 | 3.82 | 1.58913 / 61.25 | element 3 |
| 6 | -21.502 | 0.46 | air |  |
| 7 | 64.521 | 3.46 | 1.58313 / 59.46 | element 4 |
| 8 | -17.07 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -182.11 | 3.4 | 1.70154 / 41.15 | element 5, asphere |
| 11 | -20.394 | 1.56 | air | asphere |
| 12 | -17.163 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | 845.824 | 4.02 | air |  |
| 14 | -16.032 | 1.8 | 1.5168 / 64.2 | element 7 |
| 15 | -62.87 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.3279 | -3.19583E-06 | -6.80721E-08 | 4.78853E-09 | -5.41071E-11 |
| 10 | -138.07521 | 1.33881E-05 | 2.41135E-07 | -1.01457E-09 | -5.46551E-11 |
| 11 | -0.28454 | 3.90236E-06 | 1.78823E-07 | 8.07859E-10 | -6.49043E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.161 | mm | 0.157 | printed | Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 63.195 | mm | 0.253 | printed | Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 102.027 | mm | 0.408 | printed | Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the last lens is printed as 1.51068 and d13 as 4.20. Used here: 1.51680, the glass
  with Abbe number 64.20 of the other embodiments, and 4.02. In both numbers two digits were
  swapped. Then all focal lengths fit within 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
