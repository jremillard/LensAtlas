# Wide zoom lens for a projector with one panel, 24-26 mm, F/1.7

- lens: US6467912B1/example
- source: US6467912B1
- example: Numerical example, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- wavelength_um: 0.5461
- reading: AI

## Description

A wide and bright zoom lens for a projector whose panel has the red, green and blue dots in a
pattern, by Canon. The color error is so small that the three colors of one dot stay together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 |
|---|---|---|---|---|---|
| 1 | 24.11 | 1.73 | 40 | 25.37 | 1.75 |
| 2 | 25.7 | 1.77 | 38.2 | 21.44 | 5.67 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.686 | 4.5 | 1.49376/57.4 |  |
| 2 | 34.346 | 14.75 | air | asphere |
| 3 | 58.276 | 3.25 | 1.62193/57.1 |  |
| 4 | 25.916 | d4 | air |  |
| 5 | 32.728 | 2.5 | 1.48915/70.2 |  |
| 6 | 22.5 | 13.99 | air |  |
| 7 | 72.931 | 10.59 | 1.81078/40.9 |  |
| 8 | -23.5 | 2.5 | 1.66297/42.0 |  |
| 9 | -300.651 | 0.1 | air |  |
| 10 | infinity | 22.65 | air | stop |
| 11 | -51.845 | 2.6 | 1.81265/25.4 |  |
| 12 | 122.155 | 10.94 | 1.62556/58.2 |  |
| 13 | -46.977 | 0.2 | air |  |
| 14 | -522.658 | 7.05 | 1.62556/58.2 |  |
| 15 | -64.011 | d15 | air |  |
| 16 | 141.418 | 9.12 | 1.62556/58.1 |  |
| 17 | -73.854 | 4.06 | air |  |
| 18 | -43.805 | 3 | 1.81250/25.4 |  |
| 19 | -125.614 | 0.2 | air |  |
| 20 | 69.129 | 10.37 | 1.62556/58.1 |  |
| 21 | -251.658 | 20 | air |  |
| 22 | infinity | 5.6 | 1.49200/58.6 |  |
| 23 | infinity | 6.569683 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.176309 | -4.79786E-07 | -4.14749E-09 | 2.97471E-12 | -1.94906E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.11 | mm | 0.0964 | printed | table |
| f_2 | focal length | position 2 | 25.7 | mm | 0.103 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent does not say for which light it is. The glasses are in the glass catalogs with
  this index at the e line (546.1 nm), none at the d line: 1.48915 / 70.2 is the glass with 1.48749
  at the d line.
