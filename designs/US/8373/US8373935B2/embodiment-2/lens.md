# Wide-angle projection lens, 15.1 mm, f/2

- lens: US8373935B2/embodiment-2
- source: US8373935B2
- example: Embodiment 2 (Tables 3 and 4), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.09
- f_number: 2
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: AI

## Description

A fixed projection lens by Young Optics. It throws the picture of a small display, which stands
behind the prism, onto a screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.78 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.1 | 2 | 1.49 / 57.44 | element 1, asphere |
| 2 | 9.04 | 12.96 | air | asphere |
| 3 | 37.66 | 3.15 | 1.80 / 42.23 | element 2 |
| 4 | -25.52 | 7.56 | air |  |
| 5 | -12.59 | 3.49 | 1.53 / 55.95 | element 3, asphere |
| 6 | -28.18 | 1.06 | air | asphere |
| 7 | -29.5 | 1.2 | 1.81 / 25.43 | element 4 |
| 8 | 24.5 | 8.03 | 1.62 / 63.33 | element 5 |
| 9 | -16.67 | 0.1 | air |  |
| 10 | 38 | 5.96 | 1.50 / 81.55 | element 6 |
| 11 | -26 | 8.76 | air |  |
| 12 | infinity | 16 | 1.59 / 61.27 | prism of the projector |
| 13 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.4E-04 | -4.8E-06 | 5.08E-08 | -3.02E-10 | 7.59E-13 |
| 2 | 0 | 2.73E-04 | -4.32E-06 | -3.97E-08 | 1.34E-09 | -1.35E-11 |
| 5 | 0 | 4.54E-04 | -2.74E-06 | 3.58E-09 | 4.506E-11 | 0 |
| 6 | 0 | 4.1E-04 | -1.12E-06 | -1.5E-08 | 1.173E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 2 | mm | 0.58 | printed | Table 3 |
| f | focal length |  | 15.09 | mm | 0.0604 | printed | the text behind Table 4, printed as 15.9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With this table the light comes together 0.4 to 0.8 mm behind the printed image, for all examples
  of the patent alike. The display has a cover glass, and the table does not name one.
- Embodiment 6 (tables 11 and 12) is left out: its focal length is 4 % off and the edge of its field
  is not sharp.
- The text prints the focal length as 15.9 mm. The other examples and the table say 15.1 mm, so it
  may be a misprint of 15.09.
- The table was read by an AI from the text of the patent and traced before it was taken.
