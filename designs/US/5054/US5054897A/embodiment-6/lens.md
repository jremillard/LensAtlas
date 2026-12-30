# Video lens, 8 elements, 9 to 18 mm, f/2 to 2.6

- lens: US5054897A/embodiment-6
- source: US5054897A
- example: Embodiment 6 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 18
- f_number: 2 to 2.6
- half_field_deg: 25.5 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Ricoh Company, Ltd. from the patent "Plastic zoom lens". It has 8 elements and 4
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

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 9 | 2 | 25.5 | 19.649 | 12.17119 |
| 2 | 12.7 | not given | not given | 9.235 | 15.15555 |
| 3 | 18 | 2.6 | 13 | 1.871 | 19.37739 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.531 | 1 | 1.834 / 37.3 | element 1 |
| 2 | 7.906 | 3.49 | air |  |
| 3 | -61.112 | 1.6 | 1.49154 / 57.8 | element 2, asphere |
| 4 | 12.298 | 1.07 | air |  |
| 5 | 13.018 | 2.5 | 1.585 / 29.3 | element 3, asphere |
| 6 | 69.377 | d6 | air |  |
| 7 | infinity | 1.2 | 1.49154 / 57.8 | stop |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 1.5 | air |  |
| 10 | 57.738 | 2.8 | 1.5168 / 64.2 | element 5 |
| 11 | -21.996 | 0.2 | air |  |
| 12 | 8.91 | 5 | 1.49154 / 57.8 | element 6, asphere |
| 13 | -33.652 | 0.54 | air |  |
| 14 | -20.629 | 3.41 | 1.585 / 29.3 | element 7, asphere |
| 15 | 7.377 | 1.26 | air |  |
| 16 | 15.906 | 3 | 1.5168 / 64.2 | element 8 |
| 17 | -19.62 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -150.258 | -1.3602E-05 | 3.0888E-07 |
| 5 | 0.41074 | -3.0093E-06 | 1.5012E-07 |
| 12 | -0.044004 | 0 | 0 |
| 14 | 2.26345 | -1.4319E-05 | 8.9951E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 12.7 | mm | 0.0508 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is used as printed, in a formula with 1+K; B and C are the terms of 4th and 6th order.
- The table prints also small moves of the focus by temperature or pressure (delta bf); they are not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
