# Phone lens, 6 elements, 1.4572 mm, f/2.8

- lens: US9927597B2/embodiment-5
- source: US9927597B2
- example: Embodiment 5, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4572
- f_number: 2.8
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.4572 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4951 | 0.22 | 1.546 / 56.093 | asphere |
| 2 | 3.1615 | 0.2183 | air | asphere |
| 3 | 10.4374 | 0.23 | 1.646 / 23.517 | asphere |
| 4 | 7.8188 | 0.2636 | air | asphere |
| 5 | infinity | -0.0354 | air | stop |
| 6 | 1.253 | 0.5519 | 1.546 / 56.093 | asphere |
| 7 | -0.8153 | 0.1382 | air | asphere |
| 8 | -3.9162 | 0.2358 | 1.646 / 23.517 | asphere |
| 9 | 1.518 | 0.1387 | air | asphere |
| 10 | -2.902 | 0.5683 | 1.546 / 56.093 | asphere |
| 11 | -0.597 | 0.122 | air | asphere |
| 12 | 1.5638 | 0.3 | 1.546 / 56.093 | asphere |
| 13 | 0.4951 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.1442 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -80.3668 | 1.529E-01 | -1.862E-01 | 1.169E-01 | -2.61E-02 |
| 2 | 0 | 5.533E-01 | -6.192E-01 | 2.104E-01 | 6.734E-01 |
| 3 | -1503.7848 | -5.3E-02 | -1.3219E+00 | 1.371E+00 | -6.9362E+00 |
| 4 | 0 | -3.563E-01 | -5.45E-01 | -3.4706E+00 | 1.7979E+01 |
| 6 | 5.0649 | -7.239E-01 | -2.4972E+00 | 2.8555E+00 | -8.27358E+01 |
| 7 | -4.5786 | -9.866E-01 | -1.4118E+00 | 6.3387E+00 | -2.76194E+01 |
| 8 | -36.4266 | -1.0096E+00 | -3.3123E+00 | 1.056E+01 | -1.69176E+01 |
| 9 | 1.828 | -5.96E-01 | -5.814E-01 | 3.7862E+00 | -7.0667E+00 |
| 10 | -11.1589 | 3.032E-01 | -1.209E-01 | -4.477E-01 | 4.078E-01 |
| 11 | -0.7773 | 6.512E-01 | -1.0378E+00 | 1.3466E+00 | -2.961E-01 |
| 12 | -41.4454 | -3.791E-01 | 1.379E-01 | 8.71E-02 | -1.53E-02 |
| 13 | -4.291 | -3.004E-01 | 2.79E-01 | -1.859E-01 | 6.88E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4572 | mm | 0.00583 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 138 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
