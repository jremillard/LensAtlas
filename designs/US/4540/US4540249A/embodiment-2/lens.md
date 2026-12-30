# Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5

- lens: US4540249A/embodiment-2
- source: US4540249A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.5 to 34.5
- f_number: 3.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 10 elements and 1
aspheric surface. The focal length is 21.5 to 34.5 mm at f/3.5, with a half field of 45 degrees. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d6 | d20 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.5 | 3.5 | 37.28 | 36.76 | 45 |
| 2 | 34.5 | 3.5 | 15.27 | 50.11 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.919 | 2.4 | 1.78797 / 47.5 | element 1 |
| 2 | 20.92 | 6 | air |  |
| 3 | 33.477 | 2 | 1.49108 / 57.6 | element 2, asphere |
| 4 | 20.822 | 6 | air |  |
| 5 | 54.472 | 3 | 1.72825 / 28.3 | element 3 |
| 6 | 88.146 | d6 | air |  |
| 7 | 66.935 | 1.8 | 1.6727 / 57.6 | element 4 |
| 8 | -90.139 | 1 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 29.859 | 4.5 | 1.62588 / 35.6 | element 5 |
| 11 | -17.539 | 1 | 1.79668 / 45.5 | element 6 |
| 12 | 34.344 | 0.1 | air |  |
| 13 | 22.33 | 9.5 | 1.54739 / 53.6 | element 7 |
| 14 | -25.976 | 2 | air |  |
| 15 | -33.725 | 1.5 | 1.80518 / 25.4 | element 8 |
| 16 | 23.194 | 2 | air |  |
| 17 | -53.782 | 3.5 | 1.50137 / 56.5 | element 9 |
| 18 | -18.255 | 0.4 | air |  |
| 19 | 35.814 | 3.5 | 1.5186 / 70.1 | element 10 |
| 20 | -700.199 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.7E-05 | -4.521E-10 | -3.719E-14 | 3.4E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.76 | mm | 0.1 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 50.11 | mm | 0.1 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field at the short end is half of the 90 degrees that the text names for all the
  embodiments ("90 degrees or greater").
- Surface 9 has the printed radius .000 and air on both sides. It is read as the plane of the
  diaphragm.
- The text does not print the formula of the asphere. C4 to C10 are used as the terms of the height
  to the power 4 to 10 on a spherical surface.
- The aspheric lens is of plastic (methacrylic resin).
- The table was read by an AI from the text of the patent and traced before it was taken.
