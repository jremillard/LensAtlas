# Wide-angle camera lens, 7 elements, 1.377 mm, f/2, field 195 degrees

- lens: US10634885B2/embodiment-3
- source: US10634885B2
- example: Embodiment 3, tables 5 and 6 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.377
- f_number: 2.0
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens of plastic and glass lenses by Nidec Sankyo, for cameras in cars. The last two lenses
are cemented.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 1.3 | 1.491 / 58.3 |  |
| 2 | 3.965 | 2.8 | air |  |
| 3 | 35.94 | 0.7 | 1.531 / 56.0 | asphere |
| 4 | 2.067 | 2.12 | air | asphere |
| 5 | -2.98 | 0.55 | 1.531 / 56.0 | asphere |
| 6 | -16.7 | 0.1 | air | asphere |
| 7 | 17.14 | 1.19 | 1.635 / 24.2 | asphere |
| 8 | -4.3 | 0.1 | air | asphere |
| 9 | infinity | 0.617 | air | stop |
| 10 | 6.58 | 1.46 | 1.531 / 56.0 | asphere |
| 11 | -3.15 | 0.433 | air | asphere |
| 12 | -1510 | 0.6 | 1.635 / 24.2 | asphere |
| 13 | 1.4 | 4.5 | 1.531 / 56.0 | asphere |
| 14 | -2.29 | 1.42 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 16 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.194E-03 | 7.444E-04 | 5.046E-04 | -1.143E-04 | 2.252E-05 | -2.675E-06 | 0 |
| 4 | -0.321 | 0 | -1.572E-02 | 0 | 3.384E-03 | 0 | -9.341E-04 | 4.776E-05 |
| 5 | 0 | 0 | -4.639E-03 | 0 | 2.862E-03 | 0 | -2.192E-04 | 4.083E-06 |
| 6 | -0.01765 | 0 | 7.42E-03 | 0 | 3.176E-03 | 0 | 6.793E-04 | 6.234E-05 |
| 7 | -1.367 | 0 | 2.679E-03 | 0 | 1.978E-03 | 0 | 7.346E-04 | 4.263E-05 |
| 8 | 0 | 0 | 8.806E-03 | 0 | 2.753E-04 | 0 | 4.909E-04 | 0 |
| 10 | 0 | 0 | 2.184E-03 | 0 | 5.375E-04 | 0 | 2.292E-05 | 0 |
| 11 | 0 | 0 | 1.434E-03 | 0 | 1.167E-03 | 0 | 8.612E-05 | -3.365E-08 |
| 12 | 0 | 0 | -8.467E-03 | 0 | 3.618E-04 | 0 | 7.739E-05 | -2.624E-05 |
| 13 | -0.869 | 0 | -4.023E-03 | 0 | -1.569E-03 | 0 | 3.783E-04 | -1.779E-05 |
| 14 | -2.945 | 0 | -2.838E-03 | 0 | 2.6E-05 | 0 | 2.608E-05 | -1.805E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.377 | mm | 0.00551 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
