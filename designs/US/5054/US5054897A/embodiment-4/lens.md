# Video lens, 8 elements, 9 to 18 mm, f/2 to 2.6

- lens: US5054897A/embodiment-4
- source: US5054897A
- example: Embodiment 4 in text.md
- type: video lens
- elements: 8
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
| 1 | 9 | 2 | 25.5 | 18.752 | 12.76564 |
| 2 | 12.7 | not given | not given | 8.859 | 15.90403 |
| 3 | 18 | 2.6 | 13 | 1.863 | 20.34192 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.341 | 1.1 | 1.8061 / 40.7 | element 1 |
| 2 | 8.002 | 3.47 | air |  |
| 3 | 720.186 | 1.5 | 1.4997 / 56.1 | element 2 |
| 4 | 12.685 | 1.09 | air | asphere |
| 5 | 12.882 | 2.5 | 1.585 / 29.3 | element 3 |
| 6 | 46.704 | d6 | air | asphere |
| 7 | infinity | 1.2 | 1.49154 / 57.8 | stop |
| 8 | infinity | 1.5 | air |  |
| 9 | infinity | 1.5 | air |  |
| 10 | 56.099 | 2.7 | 1.5168 / 64.2 | element 5 |
| 11 | -23.232 | 0.2 | air |  |
| 12 | 9.013 | 5.3 | 1.49154 / 57.8 | element 6, asphere |
| 13 | -32.337 | 0.55 | air |  |
| 14 | -20.562 | 3.12 | 1.585 / 29.3 | element 7, asphere |
| 15 | 7.546 | 1.26 | air |  |
| 16 | 16.028 | 2.8 | 1.5168 / 64.2 | element 8 |
| 17 | -19.28 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.54052 | -4.1292E-05 | -2.6739E-07 |
| 6 | -1.48198 | -1.307E-05 | 9.1566E-08 |
| 12 | -0.048243 | -6.2615E-06 | 0 |
| 14 | 2.3435 | -1.4813E-05 | 8.3069E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12.7 | mm | 0.0508 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is used as printed, in a formula with 1+K; B and C are the terms of 4th and 6th order.
- The table prints also small moves of the focus by temperature or pressure (delta bf); they are not
  used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
