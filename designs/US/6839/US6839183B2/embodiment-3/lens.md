# Wide zoom lens for a digital camera, 4.33-10.2 mm, f/2.40, embodiment 3

- lens: US6839183B2/embodiment-3
- source: US6839183B2
- example: Embodiment 3, table 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 10.18
- f_number: 2.4 to 2.8
- half_field_deg: 40.32 to 19.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal device". It has 9 elements and 4 aspheric surfaces. The focal length is 4.33 to 10.18 mm at
f/2.4 to 2.8, with a half field of 40.32 to 19.17 degrees. The table gives 3 positions.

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
| 1 | 4.33 | 2.4 | 40.32 | 13.7 | 1.45 | 3.107 | 0.9998893 |
| 2 | 6.64 | not given | not given | 6.31 | 4.76 | 2.908 | 0.9998084 |
| 3 | 10.18 | 2.8 | 19.17 | 1.43 | 9.54 | 2.759 | 1.000129 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.947 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 7.115 | 1.24 | air |  |
| 3 | 14.097 | 1.01 | 1.7433 / 49.33 | element 2 |
| 4 | 5.017 | 1.39 | air | asphere |
| 5 | 9.458 | 2.38 | 1.72825 / 28.32 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.313 | 2.75 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -16.434 | 0.3 | air |  |
| 10 | -11.973 | 0.8 | 1.80518 / 25.46 | element 5 |
| 11 | 4.989 | 0.45 | air |  |
| 12 | 7.515 | 1.6 | 1.58913 / 61.25 | element 6 |
| 13 | 20.251 | 0.1 | air |  |
| 14 | 13.893 | 1.86 | 1.48749 / 70.44 | element 7 |
| 15 | -11.395 | d15 | air | asphere |
| 16 | 12.322 | 1.65 | 1.48749 / 70.44 | element 8, asphere |
| 17 | 83.54 | d17 | air |  |
| 18 | infinity | 3.25 | 1.5168 / 64.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.02022E-03 | -3.93818E-05 | 1.97916E-06 | -1.53007E-07 | -4.44419E-09 | 7.31585E-10 | -2.6246E-11 | 1.9261E-13 |
| 8 | 0 | -2.24405E-04 | -8.90364E-06 | 4.63818E-07 | -2.3746E-08 | 0 | 0 | 0 | 0 |
| 15 | 0 | 5.53413E-04 | 4.41225E-05 | -3.6529E-06 | 2.40663E-07 | 0 | 0 | 0 | 0 |
| 16 | 0 | -2.20885E-04 | 1.16366E-05 | -8.37756E-07 | 3.42795E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | Embodiment 3, table 5 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 3, table 5 in text.md |
| f_3 | focal length | position 3 | 10.18 | mm | 0.0407 | printed | Embodiment 3, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- Lost minus sign: `A16` of surface 4 is printed as 2.62460e-11. With the minus sign, as in the
  first embodiment, the spot of light at 0.7 of the field is 13 instead of 210 micrometers wide at
  the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
