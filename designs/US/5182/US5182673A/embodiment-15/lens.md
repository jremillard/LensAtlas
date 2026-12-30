# Zoom lens, 8 elements, 36.499 to 101.997 mm, f/2.86 to 5.9

- lens: US5182673A/embodiment-15
- source: US5182673A
- example: Embodiment 15 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.499 to 101.997
- f_number: 2.86 to 5.9
- half_field_deg: 31.8 to 11.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.499 to 101.997 mm at f/2.86 to
5.9, with a half field of 31.8 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.499 | 2.86 | 31.8 | 28.172 | 7.164108 |
| 2 | 60.998 | not given | not given | 11.052 | 17.39886 |
| 3 | 101.997 | 5.9 | 11.85 | 0.8 | 34.52012 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -93.737 | 0.8 | 1.91044 / 40.8 | element 1 |
| 2 | 29.485 | 1.143 | air |  |
| 3 | 31.487 | 4.299 | 1.84701 / 25.46 | element 2 |
| 4 | 232.191 | d4 | air |  |
| 5 | 17.5 | 6.452 | 1.50451 / 81.61 | element 3 |
| 6 | -40.845 | 0.8 | 1.8847 / 32.18 | element 4 |
| 7 | -83.846 | 3.962 | air |  |
| 8 | infinity | 0.889 | air | stop |
| 9 | 33.759 | 4.794 | 1.50764 / 65.13 | element 5, asphere |
| 10 | -23.442 | 0.1 | air |  |
| 11 | -25.203 | 0.8 | 1.91044 / 40.8 | element 6 |
| 12 | 267.878 | 6.04 | air |  |
| 13 | infinity | 15.358 | air |  |
| 14 | 170.032 | 2.257 | 1.8939 / 23.83 | element 7 |
| 15 | -128.398 | 6.334 | air |  |
| 16 | -12.593 | 0.8 | 1.50451 / 81.61 | element 8, asphere |
| 17 | -88.621 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -4.002919 | -1.86006E-05 | -2.02706E-07 | 1.8226E-10 | -7.14893E-12 |
| 16 | -0.70535 | -7.59698E-06 | 3.04099E-08 | -3.14089E-10 | 3.98054E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.499 | mm | 0.146 | printed | Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 60.998 | mm | 0.244 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 101.997 | mm | 0.408 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
