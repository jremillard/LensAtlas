# Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7

- lens: US5054897A/embodiment-2
- source: US5054897A
- example: Embodiment 2 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 19
- f_number: 2 to 2.7
- half_field_deg: 26.5 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Ricoh Company, Ltd. from the patent "Plastic zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 8.5 to 19 mm at f/2 to 2.7, with a half field of 26.5 to 12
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 8.5 | 2 | 26.5 | 21.038 | 7.716 | 0.998083 |
| 2 | 12.7 | not given | not given | 9.565 | 11.149 | 0.9973894 |
| 3 | 19 | 2.7 | 12 | 1.891 | 16.282 | 0.9956067 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.406 | 1.1 | 1.834 / 37.3 | element 1 |
| 2 | 8.306 | 2.89 | air |  |
| 3 | -37.102 | 1.5 | 1.49154 / 57.8 | element 2, asphere |
| 4 | 13.451 | 1.11 | air |  |
| 5 | 13.557 | 2.5 | 1.585 / 29.3 | element 3 |
| 6 | 671.382 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 31.829 | 2.7 | 1.5168 / 64.2 | element 4 |
| 9 | -25.755 | 0.2 | air |  |
| 10 | 8.692 | 5.1 | 1.49154 / 57.8 | element 5, asphere |
| 11 | -38.601 | 0.5 | air |  |
| 12 | -19.994 | 2.46 | 1.585 / 29.3 | element 6 |
| 13 | 7.04 | 1.25 | air | asphere |
| 14 | 15.485 | 2.8 | 1.5168 / 64.2 | element 7 |
| 15 | -18.251 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -25.8014 | 1.8241E-06 | 5.449E-07 |
| 6 | -1331.74 | 7.877E-07 | 5.1245E-08 |
| 10 | -0.022586 | -6.9179E-06 | 2.0174E-07 |
| 13 | 0.060281 | 3.8547E-05 | -1.799E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.034 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.7 | mm | 0.0508 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19 | mm | 0.076 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is used as printed, in a formula with 1+K; B and C are the terms of 4th and 6th order.
- The table prints also small moves of the focus by temperature or pressure (delta bf); they are not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
