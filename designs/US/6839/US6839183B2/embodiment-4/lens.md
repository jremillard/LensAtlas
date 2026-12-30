# Wide zoom lens for a digital camera, 5.46-10.3 mm, f/2.80, embodiment 4

- lens: US6839183B2/embodiment-4
- source: US6839183B2
- example: Embodiment 4, table 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.46 to 10.28
- f_number: 2.8
- half_field_deg: 33.95 to 19.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal device". It has 7 elements and 4 aspheric surfaces. The focal length is 5.46 to 10.28 mm at
f/2.8, with a half field of 33.95 to 19.18 degrees. The table gives 3 positions.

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
| 1 | 5.46 | 2.8 | 33.95 | 10.54 | 1.97 | 3.488 | 0.9995043 |
| 2 | 7.49 | not given | not given | 6.07 | 5.32 | 2.941 | 1.000493 |
| 3 | 10.28 | 2.8 | 19.18 | 2.61 | 9.08 | 2.662 | 0.9995832 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.264 | 1.19 | 1.8061 / 40.74 | element 1 |
| 2 | 4.339 | 1.79 | air | asphere |
| 3 | 10.025 | 1.71 | 1.84666 / 23.78 | element 2 |
| 4 | 83.514 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 5.254 | 2.89 | 1.72342 / 37.99 | element 3, asphere |
| 7 | -12.832 | 0.21 | air |  |
| 8 | -10.581 | 0.8 | 1.80518 / 25.46 | element 4 |
| 9 | 4.956 | 0.39 | air |  |
| 10 | 7.243 | 2.6 | 1.5168 / 64.2 | element 5 |
| 11 | -10.538 | d11 | air | asphere |
| 12 | 8.736 | 1.65 | 1.48749 / 70.44 | element 6, asphere |
| 13 | 20.34 | d13 | air |  |
| 14 | infinity | 3.25 | 1.5168 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.25158E-03 | -7.36058E-05 | 4.71145E-06 | -3.52523E-07 | -2.48578E-08 | 1.63867E-09 | 8.60799E-11 | -6.99256E-12 |
| 6 | 0 | -2.71931E-04 | -4.28856E-06 | 1.39331E-07 | -1.82447E-08 | 0 | 0 | 0 | 0 |
| 11 | 0 | 5.27088E-04 | 5.38798E-05 | -4.49466E-06 | 3.84591E-07 | 0 | 0 | 0 | 0 |
| 12 | 0 | -2.37561E-04 | 1.80259E-05 | -1.22704E-06 | 4.26973E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.46 | mm | 0.0218 | printed | Embodiment 4, table 7 in text.md |
| f_2 | focal length | position 2 | 7.49 | mm | 0.03 | printed | Embodiment 4, table 7 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | Embodiment 4, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `A6` of surface 11 is printed as "A5"; it stands between A4 and A8.
- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
