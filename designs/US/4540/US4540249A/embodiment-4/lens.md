# Zoom lens, 12 elements, 21.5 to 40.43 mm, f/3.5 to 4.5

- lens: US4540249A/embodiment-4
- source: US4540249A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 12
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

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 12 elements and 1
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

| position | focal length | F-number | d8 | d23 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.5 | 3.5 | 27.79 | 41.11 | 45 |
| 2 | 40.43 | 4.5 | 0.45 | 60.55 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64 | 2.4 | 1.78797 / 47.5 | element 1 |
| 2 | 25 | 4.35 | air |  |
| 3 | 32.377 | 2 | 1.49823 / 59.2 | element 2, asphere |
| 4 | 20.597 | 4 | air |  |
| 5 | 52 | 2 | 1.78797 / 47.5 | element 3 |
| 6 | 23.391 | 8 | air |  |
| 7 | 30.761 | 3 | 1.72825 / 28.3 | element 4 |
| 8 | 73.742 | d8 | air |  |
| 9 | 66.015 | 1.8 | 1.66446 / 35.9 | element 5 |
| 10 | -83.552 | 1 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 28.422 | 3 | 1.6223 / 53.1 | element 6 |
| 13 | -19.165 | 1 | 1.79668 / 45.5 | element 7 |
| 14 | 33.767 | 0.1 | air |  |
| 15 | 21.715 | 1 | 1.54739 / 53.6 | element 8 |
| 16 | 16.01 | 4 | 1.54814 / 45.9 | element 9 |
| 17 | -52.192 | 3.1 | air |  |
| 18 | -41.838 | 1.5 | 1.80518 / 25.4 | element 10 |
| 19 | 25.09 | 2 | air |  |
| 20 | -49.505 | 3.5 | 1.50137 / 56.5 | element 11 |
| 21 | -18.307 | 0.4 | air |  |
| 22 | 323.983 | 2.8 | 1.51835 / 60.3 | element 12 |
| 23 | -32.421 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.365E-05 | 1.277E-09 | 4.86E-11 | 7E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.11 | mm | 0.1 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 40.43 | mm | 0.162 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.55 | mm | 0.1 | printed | Fourth Embodiment in text.md |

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
