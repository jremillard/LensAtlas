# Projection lens, 4 elements, 9.788 mm

- lens: US8363327B2/example-3
- source: US8363327B2
- example: Example 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.788
- half_field_deg: 20.43
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Young Optics from the patent "Projection lens". It has 4 elements with 4
aspheric surfaces. The focal length is 9.788 mm, with a half field of 20.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 20.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.776516 | 3.482329 | 1.525279 / 55.95076 | asphere |
| 2 | -4.446563 | 0.1 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 6.00666 | 2.598185 | 1.772626 / 51.7087 |  |
| 5 | -25.4669 | 0.1 | air |  |
| 6 | 10.35014 | 0.960749 | 1.631919 / 23.41612 | asphere |
| 7 | 2.713581 | 7.12426 | air | asphere |
| 8 | 7.651979 | 3.166515 | 1.601346 / 39.54482 |  |
| 9 | 100 | 0.390549 | air |  |
| 10 | infinity | 0.4 | 1.508469 / 61.1878 | plane plate |
| 11 | infinity | 0.306 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.10322 | 4.2786E-03 | 5.2221E-05 | -3.3462E-06 | 6.404E-07 | 3.655E-09 |
| 2 | 0.021622 | 4.7757E-03 | -1.3994E-04 | 1.6883E-05 | -1.1131E-06 | 4.6044E-08 |
| 6 | 2.851412 | -6.6591E-04 | -6.6794E-04 | 8.9464E-05 | -5.1307E-06 | 1.0167E-08 |
| 7 | -0.02162809 | -9.2097E-03 | -6.4783E-04 | 1.9084E-05 | 8.4116E-06 | -2.8232E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.788 | mm | 0.0392 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The display stands a little behind the image of a far screen: the lens is sharp for a screen at
  about 0.7 m. The patent gives no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
