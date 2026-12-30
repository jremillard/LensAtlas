# Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.71 to 4.06

- lens: US6771433B2/embodiment-7
- source: US6771433B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.28
- f_number: 2.71 to 4.06
- half_field_deg: 40.3 to 18.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.28 mm at f/2.71 to 4.06, with a half field of 40.3 to 18.94 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.71 | 40.3 | 11.68 | 1.44 | 3.044 | 0.9992263 |
| 2 | 6.64 | not given | not given | 5.48 | 4.85 | 2.873 | 0.9983239 |
| 3 | 10.28 | 4.06 | 18.94 | 1.4 | 10.18 | 2.528 | 0.9975021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.748 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 7.443 | 0.89 | air |  |
| 3 | 13.728 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.394 | 1.5 | air | asphere |
| 5 | 8.857 | 2 | 1.72825 / 28.32 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.337 | 2.41 | 1.744 / 44.9 | element 4, asphere |
| 9 | -198.17 | 0.52 | air |  |
| 10 | -42.607 | 0.88 | 1.80518 / 25.46 | element 5 |
| 11 | 4.924 | 0.21 | air |  |
| 12 | 6.33 | 2.51 | 1.5168 / 64.2 | element 6 |
| 13 | -12.154 | d13 | air | asphere |
| 14 | 13.923 | 1.68 | 1.48749 / 70.44 | element 7, asphere |
| 15 | -117.275 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.42635E-03 | -6.33122E-05 | 2.18856E-06 | -1.81517E-07 | -1.54734E-08 | 5.3851E-10 | 7.16118E-11 | -4.28124E-12 |
| 8 | 0 | -2.71616E-04 | -1.37281E-05 | 2.07664E-06 | -1.81165E-07 | 0 | 0 | 0 | 0 |
| 13 | 0 | 9.17882E-04 | 5.21195E-05 | -1.0541E-06 | 3.21835E-07 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.69023E-04 | 3.06885E-05 | -2.70949E-06 | 9.2438E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of surface 13 as -12.554. It is read as -12.154: only then do the
  printed focal lengths follow and does the image stay in place.
- The text prints A12 of surface 4 as -1.54734 x 10^-9. It is read as 10^-8. Only sharp images at
  all three positions, over the whole field, follow with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
