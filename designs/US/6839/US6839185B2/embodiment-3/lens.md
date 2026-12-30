# Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.60, embodiment 3

- lens: US6839185B2/embodiment-3
- source: US6839185B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.86
- f_number: 2.6 to 4.36
- half_field_deg: 39.23 to 15.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 9 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.86 mm at f/2.6 to 4.36, with a half field of 39.23 to 15.53 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.6 | 39.23 | 19.901 | 3.7 | 4.517 | 1.000399 |
| 2 | 10.04 | not given | not given | 8.018 | 8.581 | 4.685 | 1.000399 |
| 3 | 16.86 | 4.36 | 15.53 | 1.5 | 18.198 | 3.494 | 1.00019 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.839 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 9.437 | 1.51 | air |  |
| 3 | 16.832 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.14 | 2.99 | air | asphere |
| 5 | 15.218 | 2.65 | 1.74077 / 27.76 | element 3 |
| 6 | -7565.401 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.387 | 1.88 | 1.7725 / 49.62 | element 4, asphere |
| 9 | 86.781 | 1.75 | air |  |
| 10 | 19.477 | 2.9 | 1.80518 / 25.46 | element 5 |
| 11 | 5 | 2.76 | 1.5168 / 64.2 | element 6 |
| 12 | 11.679 | 0.31 | air |  |
| 13 | 32.514 | 1.46 | 1.62299 / 58.12 | element 7 |
| 14 | -28.433 | d14 | air | asphere |
| 15 | 16.631 | 1.84 | 1.58913 / 61.25 | element 8, asphere |
| 16 | 73.885 | d16 | air |  |
| 17 | infinity | 1.43 | 1.5168 / 64.2 | element 9 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.74529E-04 | -7.07111E-06 | 3.3108E-07 | -2.12578E-08 | 4.72698E-10 | -1.41429E-12 | -1.23287E-13 | 1.26129E-15 |
| 8 | 0 | -9.27221E-05 | -2.00691E-07 | -5.99813E-08 | 1.95311E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | 1.17533E-04 | 1.28941E-05 | -1.26885E-06 | 6.09645E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.91397E-05 | 3.80313E-06 | -1.67517E-07 | 3.09028E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.86 | mm | 0.0674 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
