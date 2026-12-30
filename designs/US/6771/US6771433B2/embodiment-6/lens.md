# Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.73 to 4.1

- lens: US6771433B2/embodiment-6
- source: US6771433B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.28
- f_number: 2.73 to 4.1
- half_field_deg: 40.29 to 18.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.28 mm at f/2.73 to 4.1, with a half field of 40.29 to 18.97 degrees. The table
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.73 | 40.29 | 11.64 | 1.44 | 3.096 | 1.000013 |
| 2 | 6.64 | not given | not given | 5.48 | 4.89 | 2.892 | 0.9998645 |
| 3 | 10.28 | 4.1 | 18.97 | 1.4 | 10.18 | 2.559 | 1.000102 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.685 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 7.403 | 0.95 | air |  |
| 3 | 14.152 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.479 | 1.41 | air | asphere |
| 5 | 8.729 | 2.01 | 1.72825 / 28.32 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.652 | 3.87 | 1.744 / 44.9 | element 4, asphere |
| 9 | -14.306 | 0.8 | 1.80518 / 25.46 | element 5 |
| 10 | 5.615 | 0.35 | air |  |
| 11 | 11.62 | 1.55 | 1.63854 / 55.45 | element 6 |
| 12 | -13.784 | d12 | air | asphere |
| 13 | 13.554 | 1.65 | 1.48749 / 70.44 | element 7, asphere |
| 14 | -98.025 | d14 | air |  |
| 15 | infinity | 3.25 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.37618E-03 | -5.03401E-05 | 1.57384E-06 | -2.30976E-07 | -3.26464E-09 | 4.00882E-10 | 1.97709E-11 | -1.97909E-12 |
| 8 | 0 | -3.10801E-04 | -9.60865E-06 | 1.38603E-06 | -1.17724E-07 | 0 | 0 | 0 | 0 |
| 12 | 0 | 4.872E-04 | 4.48027E-05 | -1.67451E-06 | 4.32123E-07 | 0 | 0 | 0 | 0 |
| 13 | 0 | -2.44272E-04 | 2.1349E-05 | -1.6014E-06 | 5.24693E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A4 of surface 4 as -1.37618 x 10^-8. It is read as 10^-3. Only sharp images at all
  three positions, over the whole field, follow with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
