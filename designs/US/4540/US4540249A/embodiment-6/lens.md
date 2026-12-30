# Zoom lens, 11 elements, 21.5 to 34.5 mm, f/3.5

- lens: US4540249A/embodiment-6
- source: US4540249A
- example: Sixth Embodiment in text.md
- type: zoom lens
- elements: 11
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

A zoom lens by Nippon Kogaku K.K. from the patent "Wide angle zoom lens". It has 11 elements and 1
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

| position | focal length | F-number | d8 | d22 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.5 | 3.5 | 26.53 | 39.3 | 45 |
| 2 | 34.5 | 3.5 | 4.52 | 52.65 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.298 | 2.4 | 1.79668 / 45.5 | element 1 |
| 2 | 20.705 | 4.35 | air |  |
| 3 | 31.59 | 2 | 1.49823 / 59.2 | element 2, asphere |
| 4 | 21.102 | 4 | air |  |
| 5 | 48.496 | 2 | 1.79668 / 45.5 | element 3 |
| 6 | 24.91 | 5.58 | air |  |
| 7 | 30.883 | 3 | 1.72825 / 28.3 | element 4 |
| 8 | 124.59 | d8 | air |  |
| 9 | 63.647 | 1.8 | 1.6727 / 32.2 | element 5 |
| 10 | -84.941 | 1 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | 28.866 | 4.5 | 1.6223 / 53.1 | element 6 |
| 13 | -18.391 | 1 | 1.79668 / 45.5 | element 7 |
| 14 | 33.24 | 0.1 | air |  |
| 15 | 24.396 | 3.5 | 1.54739 / 53.6 | element 8 |
| 16 | -38.669 | 1.78 | air |  |
| 17 | -44.091 | 7 | 1.80518 / 25.4 | element 9 |
| 18 | 26.739 | 2 | air |  |
| 19 | -69.572 | 3.5 | 1.50137 / 56.5 | element 10 |
| 20 | -19.213 | 0.4 | air |  |
| 21 | 183.998 | 2.8 | 1.62041 / 60.3 | element 11 |
| 22 | -53.387 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.956E-05 | 1.5E-08 | 2.614E-11 | 2.83E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.5 | mm | 0.086 | printed | Sixth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.3 | mm | 0.1 | printed | Sixth Embodiment in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | Sixth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.65 | mm | 0.1 | printed | Sixth Embodiment in text.md |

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
