# Zoom lens, 10 elements, 21.5 to 34.5 mm, f/3.5

- lens: US4540249A/embodiment-7
- source: US4540249A
- example: Seventh Embodiment in text.md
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d20 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.5 | 3.5 | 23.84 | 39.54 | 45 |
| 2 | 34.5 | 3.5 | 1.84 | 52.89 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.326 | 2.4 | 1.79668 / 45.5 | element 1 |
| 2 | 20.368 | 4.35 | air |  |
| 3 | 31.281 | 2 | 1.49823 / 59.2 | element 2, asphere |
| 4 | 21.508 | 4 | air |  |
| 5 | 61.688 | 2 | 1.79668 / 45.5 | element 3 |
| 6 | 26.543 | 5.64 | air |  |
| 7 | 33.66 | 3 | 1.72825 / 28.3 | element 4 |
| 8 | 312.886 | d8 | air |  |
| 9 | 64.509 | 1.8 | 1.6727 / 32.2 | element 5 |
| 10 | -92.241 | 1 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 29.037 | 4.5 | 1.6223 / 53.1 | element 6 |
| 13 | -19.72 | 4.5 | 1.79886 / 34 | element 7 |
| 14 | -61.925 | 2.11 | air |  |
| 15 | -44.877 | 7 | 1.80518 / 25.4 | element 8 |
| 16 | 27.045 | 2 | air |  |
| 17 | -62.708 | 3.5 | 1.50137 / 56.5 | element 9 |
| 18 | -20.201 | 0.4 | air |  |
| 19 | -135.756 | 2.8 | 1.62299 / 58.2 | element 10 |
| 20 | -29.338 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.088E-05 | 1.798E-08 | 3.644E-11 | 2.63E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | Seventh Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.54 | mm | 0.1 | printed | Seventh Embodiment in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | Seventh Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.89 | mm | 0.1 | printed | Seventh Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field at the short end is half of the 90 degrees that the text names for all the
  embodiments ("90 degrees or greater").
- Surface 11 has the printed radius .000 and air on both sides. It is read as the plane of the
  diaphragm.
- The text does not print the formula of the asphere. C4 to C10 are used as the terms of the height
  to the power 4 to 10 on a spherical surface.
- The aspheric lens is of plastic (methacrylic resin).
- The table was read by an AI from the text of the patent and traced before it was taken.
