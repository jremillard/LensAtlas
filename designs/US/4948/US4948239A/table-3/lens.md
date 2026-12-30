# Zoom lens, 13 elements, 9.55 to 54.07 mm, f/1.48 to 1.9

- lens: US4948239A/table-3
- source: US4948239A
- example: Table 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.55 to 54.07
- f_number: 1.48 to 1.9
- half_field_deg: 23.81 to 4.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 9.55 to 54.07 mm at f/1.48 to 1.9, with a half field of 23.81 to 4.08
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 9.55 | 1.48 | 23.81 | 1.092 | 21.125 | 0.92 | 6.292341 |
| 2 | 21.71 | not given | not given | 11.988 | 7.257 | 3.892 | 6.293885 |
| 3 | 54.07 | 1.9 | 4.08 | 19.252 | 3.016 | 0.869 | 6.310069 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.102 | 1.5 | 1.805 / 25.5 | element 1 |
| 2 | 30.415 | 6.1 | 1.603 / 60.7 | element 2 |
| 3 | -78.618 | 0.1 | air |  |
| 4 | 22.564 | 3.6 | 1.603 / 60.7 | element 3 |
| 5 | 47.473 | d5 | air |  |
| 6 | 35.608 | 0.9 | 1.786 / 43.9 | element 4 |
| 7 | 10.48 | 2.97 | air |  |
| 8 | -12.302 | 0.9 | 1.713 / 53.9 | element 5 |
| 9 | 12.302 | 3 | 1.805 / 25.5 | element 6 |
| 10 | -619.498 | d10 | air |  |
| 11 | -19.632 | 0.8 | 1.541 / 47.2 | element 7 |
| 12 | -282.54 | d12 | air |  |
| 13 | 61.195 | 3.8 | 1.713 / 53.9 | element 8 |
| 14 | -21.053 | 1.5 | air |  |
| 15 | infinity | 2.25 | air | stop |
| 16 | 23.6368 | 3.1 | 1.713 / 53.9 | element 9 |
| 17 | 1089.8 | 2.16 | air |  |
| 18 | -18.34 | 1.9 | 1.847 / 23.8 | element 10 |
| 19 | -30.9168 | 10.664 | air |  |
| 20 | 18.9222 | 1.48 | 1.844 / 23.8 | element 11, asphere |
| 21 | 8.8262 | 6.04 | 1.546 / 45.8 | element 12 |
| 22 | -21.5958 | 5 | air |  |
| 23 | infinity | 7.5 | 1.517 / 64.2 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | 1.8 | -3.9948E-05 | 1.7405E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.55 | mm | 0.0382 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 21.71 | mm | 0.0868 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 54.07 | mm | 0.216 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of S14 without a minus sign (21.0530). It is -21.0530: with the minus
  sign all three focal lengths follow within 0.2 % and the image stays in place, without it they are
  67 % too long.
- D and E of surface S19 are taken as the terms of 4th and 6th order and K as the conic constant.
  The equation is only a picture in the text; with this reading axis rays of the full aperture focus
  within 0.06 mm.
- S numbers from S15 on are one lower than the surface numbers here, because the diaphragm has a row
  of its own.
- The table prints 16.2 behind the plane block; the focus lies 6.3 mm behind it. The text says that
  the back focal length is counted from the rear element.
- The text prints zoom spaces only for the first embodiment. They are used here too: the focal
  lengths follow within 0.2 % and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
