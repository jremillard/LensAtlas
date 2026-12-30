# Zoom lens, 9 elements, 5.97 to 16.88 mm, f/2.62 to 4.36

- lens: US6771433B2/embodiment-4
- source: US6771433B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.62 to 4.36
- half_field_deg: 39.23 to 15.52
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 9 elements and 4 aspheric surfaces. The focal
length is 5.97 to 16.88 mm at f/2.62 to 4.36, with a half field of 39.23 to 15.52 degrees. The table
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.62 | 39.23 | 20.636 | 2.137 | 5.24 | 1.001531 |
| 2 | 10.04 | not given | not given | 8.566 | 8.266 | 4.611 | 1.001589 |
| 3 | 16.88 | 4.36 | 15.52 | 1.584 | 18.481 | 3.042 | 1.001361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.388 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 10.023 | 1.26 | air |  |
| 3 | 17.18 | 1.2 | 1.7433 / 49.33 | element 2 |
| 4 | 7.054 | 2.98 | air | asphere |
| 5 | 15.475 | 2.49 | 1.71736 / 29.5 | element 3 |
| 6 | -592.689 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.278 | 1.84 | 1.6935 / 53.2 | element 4, asphere |
| 9 | 48.706 | 2.86 | air |  |
| 10 | 12.452 | 1 | 1.84666 / 23.78 | element 5 |
| 11 | 5.338 | 0.16 | air |  |
| 12 | 5.761 | 1.67 | 1.48749 / 70.44 | element 6 |
| 13 | 10.083 | 0.62 | air |  |
| 14 | 25.534 | 1.64 | 1.58913 / 61.25 | element 7 |
| 15 | -33.377 | d15 | air | asphere |
| 16 | 15.427 | 1.76 | 1.58913 / 61.25 | element 8, asphere |
| 17 | 42.788 | d17 | air |  |
| 18 | infinity | 3.33 | 1.5168 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.90444E-04 | -8.14745E-06 | 4.05425E-07 | -2.37422E-08 | 4.83887E-10 | -3.00058E-13 | -1.47703E-13 | 1.35176E-15 |
| 8 | 0 | -1.19781E-04 | -9.5708E-07 | -1.21055E-08 | -4.7452E-10 | 0 | 0 | 0 | 0 |
| 15 | 0 | 6.26695E-05 | -1.56604E-06 | 2.74416E-07 | -2.31852E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | -4.48058E-05 | 4.63819E-06 | -2.28407E-07 | 4.3743E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A4 of surface 8 as -21.19781 x 10^-4 and A8 as -1.21055 x 10^-6. They are read as
  -1.19781 x 10^-4 and -1.21055 x 10^-8. Only sharp images at all three positions, over the whole
  field, follow with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
