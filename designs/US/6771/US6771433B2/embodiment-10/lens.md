# Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.7 to 4.03

- lens: US6771433B2/embodiment-10
- source: US6771433B2
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.28
- f_number: 2.7 to 4.03
- half_field_deg: 40.29 to 18.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, variable magnification group, camera
unit and portable information terminal unit". It has 8 elements and 4 aspheric surfaces. The focal
length is 4.33 to 10.28 mm at f/2.7 to 4.03, with a half field of 40.29 to 18.97 degrees. The table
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.7 | 40.29 | 11.84 | 1.66 | 3.306 | 0.9998407 |
| 2 | 6.64 | not given | not given | 5.63 | 5.16 | 3.072 | 0.9998803 |
| 3 | 10.28 | 4.03 | 18.97 | 1.53 | 10.57 | 2.665 | 0.999552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.338 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 5.957 | 1.15 | air |  |
| 3 | 11.354 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.8 | 1.68 | air | asphere |
| 5 | 9.326 | 1.89 | 1.74077 / 27.76 | element 3 |
| 6 | 76.543 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.24 | 2.97 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -17.637 | 0.2 | air |  |
| 10 | -11.727 | 0.81 | 1.80518 / 25.46 | element 5 |
| 11 | 5.109 | 0.17 | air |  |
| 12 | 6.368 | 2.5 | 1.5168 / 64.2 | element 6 |
| 13 | -10.112 | d13 | air | asphere |
| 14 | 13.474 | 1.6 | 1.48749 / 70.44 | element 7, asphere |
| 15 | 164.596 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.1834E-03 | -5.15513E-05 | 2.55275E-06 | -2.44284E-07 | -3.45686E-09 | 1.00396E-09 | -4.09624E-11 | 2.60442E-13 |
| 8 | 0 | -2.06641E-04 | -6.64406E-06 | 1.79604E-06 | -1.275E-07 | 0 | 0 | 0 | 0 |
| 13 | 0 | 1.00672E-03 | 5.7766E-05 | -1.3511E-06 | 4.73799E-07 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.40787E-04 | 3.74286E-05 | -3.77197E-06 | 1.38975E-07 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 10.28 | mm | 0.0411 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints in the aspheric terms: A6 of surface 8 has lost its minus sign, A6 of surface 13 is
  printed as 10^-6 and read as 10^-5, A6 of surface 14 is printed as 10^-8 and read as 10^-5, and
  A10 of surface 14 is printed as "A_10 -1.38975 x 10^-7" and read as +1.38975 x 10^-7. Only sharp
  images at all three positions, over the whole field, follow with this reading.
- The table was read by an AI from the text of the patent and traced before it was taken.
