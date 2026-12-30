# Zoom lens, embodiment 3

- lens: US5677792A/embodiment-3
- source: US5677792A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.51
- f_number: 1.65 to 2.77
- half_field_deg: 29.25 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zooming optical system". It has 18 elements
with spherical surfaces only. The focal length is 1 to 11.51 mm at f/1.65 to 2.77, with a half field
of 29.25 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 | d19 | d28 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.25 | 0.16 | 3 | 1.17 | 1.14 | 1.330403 |
| 2 | 4.05 | not given | not given | 2.54 | 0.48 | 1.31 | 1.14 | 1.290517 |
| 3 | 11.51 | 2.77 | 2.8 | 3.33 | 0.7 | 0.29 | 1.14 | 1.023439 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7375 | 0.2626 | 1.60311 / 60.7 | element 1 |
| 2 | 12.2336 | 0.7002 | air |  |
| 3 | infinity | 0.2101 | 1.523 / 58.6 | element 2 |
| 4 | infinity | 0.5777 | 1.4165 / 52.2 | element 3 |
| 5 | infinity | 0.2101 | 1.523 / 58.6 | element 4 |
| 6 | infinity | 0.1751 | air |  |
| 7 | 7.7081 | 0.2451 | 1.84666 / 23.8 | element 5 |
| 8 | 3.9667 | 1.1028 | 1.60311 / 60.7 | element 6 |
| 9 | -19.8893 | 0.035 | air |  |
| 10 | 3.7864 | 0.6127 | 1.7725 / 49.6 | element 7 |
| 11 | 10.5603 | d11 | air |  |
| 12 | 8.0018 | 0.1225 | 1.7725 / 49.6 | element 8 |
| 13 | 1.1709 | 0.5094 | air |  |
| 14 | -5.315 | 0.105 | 1.713 / 53.8 | element 9 |
| 15 | 1.9159 | 0.1663 | air |  |
| 16 | 2.0181 | 0.3501 | 1.84666 / 23.8 | element 10 |
| 17 | 13.0216 | d17 | air |  |
| 18 | -2.4853 | 0.14 | 1.713 / 53.8 | element 11 |
| 19 | -32.276 | d19 | air |  |
| 20 | infinity | 0.3501 | air | stop |
| 21 | 10.0139 | 0.5252 | 1.51823 / 59 | element 12 |
| 22 | -3.4547 | 0.0263 | air |  |
| 23 | 4.9535 | 0.4726 | 1.60311 / 60.7 | element 13 |
| 24 | -11.3311 | 0.0263 | air |  |
| 25 | 3.804 | 0.3676 | 1.51633 / 64.2 | element 14 |
| 26 | 24.4906 | 0.1838 | air |  |
| 27 | -5.1796 | 0.14 | 1.80518 / 25.4 | element 15 |
| 28 | 10.8253 | d28 | air |  |
| 29 | 3.5539 | 0.4201 | 1.51633 / 64.2 | element 16 |
| 30 | -10.1088 | 0.0263 | air |  |
| 31 | 1.8311 | 0.1751 | 1.84666 / 23.8 | element 17 |
| 32 | 1.4193 | 0.1663 | air |  |
| 33 | 2.5917 | 0.3676 | 1.48749 / 70.2 | element 18 |
| 34 | 6.8372 | 0.8753 | air |  |
| 35 | infinity | 0.8753 | 1.51633 / 64.2 | glass block |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 4.05 | mm | 0.0162 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 11.51 | mm | 0.046 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end. Surfaces 3 to 6 are the
  variable-angle prism that steadies the picture; it is drawn with parallel faces.
- The text says that the object is always at 385. With it the image stays in one plane at all
  positions (1.333, 1.332, 1.348 behind the last surface). The table of positions here is for an
  object at infinity, as for the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
