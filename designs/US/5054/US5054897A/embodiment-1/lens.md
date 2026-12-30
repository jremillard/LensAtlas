# Video lens, 7 elements, 9 to 18 mm, f/2 to 2.6

- lens: US5054897A/embodiment-1
- source: US5054897A
- example: Embodiment 1 in text.md
- type: video lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18
- f_number: 2 to 2.6
- half_field_deg: 25.5 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Ricoh Company, Ltd. from the patent "Plastic zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 9 to 18 mm at f/2 to 2.6, with a half field of 25.5 to 13
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 9 | 2 | 25.5 | 16.902 | 12.89388 |
| 2 | 12.7 | not given | not given | 8.116 | 16.00062 |
| 3 | 18 | 2.6 | 13 | 1.902 | 20.39461 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.586 | 1.2 | 1.834 / 37.3 | element 1 |
| 2 | 8.356 | 3.56 | air |  |
| 3 | -61.69 | 1.7 | 1.491 / 61.4 | element 2 |
| 4 | 12.183 | 0.84 | air | asphere |
| 5 | 12.706 | 2.5 | 1.585 / 29.3 | element 3 |
| 6 | 97.396 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 111.295 | 2.1 | 1.7725 / 49.6 | element 4 |
| 9 | -28.67 | 0.2 | air |  |
| 10 | 8.34 | 4.8 | 1.491 / 61.4 | element 5, asphere |
| 11 | -30.709 | 0.55 | air |  |
| 12 | -17.654 | 2.36 | 1.585 / 29.3 | element 6 |
| 13 | 7.352 | 1.31 | air | asphere |
| 14 | 16.555 | 2.7 | 1.48749 / 70.4 | element 7 |
| 15 | -14.369 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | -0.49257 | -1.1008E-05 |
| 6 | -28.0908 | 1.3418E-07 |
| 10 | 0.013904 | -1.4912E-05 |
| 13 | 0.03031 | 6.0161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.7 | mm | 0.0508 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is used as printed, in a formula with 1+K; B and C are the terms of 4th and 6th order.
- The table prints also small moves of the focus by temperature or pressure (delta bf); they are not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
