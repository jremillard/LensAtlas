# Zoom lens, 10 elements, 21.5 to 40.43 mm, f/3.5 to 4.5

- lens: US4540249A/embodiment-5
- source: US4540249A
- example: Fifth Embodiment in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.5 to 40.43
- f_number: 3.5 to 4.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 10 elements and 1
aspheric surface. The focal length is 21.5 to 40.43 mm at f/3.5 to 4.5, with a half field of 45
degrees. The table gives 2 positions.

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
| 1 | 21.5 | 3.5 | 28.13 | 41.18 | 45 |
| 2 | 40.43 | 4.5 | 0.79 | 60.62 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.249 | 2.4 | 1.78797 / 47.5 | element 1 |
| 2 | 23.675 | 4.35 | air |  |
| 3 | 44.977 | 2 | 1.49823 / 59.2 | element 2, asphere |
| 4 | 22.143 | 4 | air |  |
| 5 | 38.293 | 2 | 1.78797 / 47.5 | element 3 |
| 6 | 23.472 | 8.85 | air |  |
| 7 | 30.745 | 3 | 1.72825 / 28.3 | element 4 |
| 8 | 64.848 | d8 | air |  |
| 9 | 82.52 | 1.8 | 1.6727 / 32.2 | element 5 |
| 10 | -82.687 | 1 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 27.869 | 3 | 1.6223 / 53.1 | element 6 |
| 13 | -20.53 | 1 | 1.79631 / 41 | element 7 |
| 14 | 39.101 | 0.1 | air |  |
| 15 | 27.071 | 5 | 1.54739 / 53.6 | element 8 |
| 16 | -285.62 | 4.17 | air |  |
| 17 | 125.878 | 1.5 | 1.80518 / 25.4 | element 9 |
| 18 | 21.151 | 2 | air |  |
| 19 | 186.118 | 5 | 1.62041 / 60.3 | element 10 |
| 20 | -24.269 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.345E-05 | 2.447E-09 | 3.162E-11 | 3.393E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | Fifth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.18 | mm | 0.1 | printed | Fifth Embodiment in text.md |
| f_2 | focal length | position 2 | 40.43 | mm | 0.162 | printed | Fifth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.62 | mm | 0.1 | printed | Fifth Embodiment in text.md |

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
