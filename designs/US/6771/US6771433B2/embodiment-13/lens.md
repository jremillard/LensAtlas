# Zoom lens, 7 elements, 5.46 to 10.29 mm, f/2.76 to 3.64

- lens: US6771433B2/embodiment-13
- source: US6771433B2
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.46 to 10.29
- f_number: 2.76 to 3.64
- half_field_deg: 33.92 to 19.03
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 7 elements and 4 aspheric surfaces. The focal
length is 5.46 to 10.29 mm at f/2.76 to 3.64, with a half field of 33.92 to 19.03 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.46 | 2.76 | 33.92 | 10.01 | 1.46 | 4.54 | 0.9995325 |
| 2 | 7.5 | not given | not given | 5.73 | 4.39 | 4.367 | 0.9995448 |
| 3 | 10.29 | 3.64 | 19.03 | 2.28 | 7.2 | 4.954 | 1.000161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.673 | 1 | 1.8061 / 40.74 | element 1 |
| 2 | 4.108 | 1.5 | air | asphere |
| 3 | 8.797 | 1.75 | 1.84666 / 23.78 | element 2 |
| 4 | 56.875 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 5.276 | 2.39 | 1.72342 / 37.99 | element 3, asphere |
| 7 | -16.39 | 0.23 | air |  |
| 8 | -10.483 | 0.8 | 1.80518 / 25.46 | element 4 |
| 9 | 5.803 | 0.21 | air |  |
| 10 | 7.974 | 2.29 | 1.5168 / 64.2 | element 5 |
| 11 | -9.846 | d11 | air | asphere |
| 12 | 13.22 | 1.55 | 1.48749 / 70.44 | element 6, asphere |
| 13 | 132.376 | d13 | air |  |
| 14 | infinity | 3.25 | 1.5168 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.41341E-03 | -8.23203E-05 | 3.51562E-06 | -4.08048E-07 | -2.02424E-08 | 1.46185E-09 | 8.49258E-11 | -8.86489E-12 |
| 6 | 0 | -1.06275E-04 | 7.68066E-06 | 1.00953E-06 | -4.21879E-08 | 0 | 0 | 0 | 0 |
| 11 | 0 | 9.01094E-04 | 6.60691E-05 | -4.27954E-07 | 6.21148E-07 | 0 | 0 | 0 | 0 |
| 12 | 0 | -3.07368E-04 | 2.58407E-05 | -1.98853E-06 | 6.58622E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.46 | mm | 0.0218 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.03 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A10 of surface 6 as -4.21879 x 10^-7. It is read as 10^-8. Only sharp images at
  all three positions, over the whole field, follow with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
