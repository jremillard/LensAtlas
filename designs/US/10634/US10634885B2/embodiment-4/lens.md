# Wide-angle camera lens, 7 elements, 1.315 mm, f/2, field 195 degrees

- lens: US10634885B2/embodiment-4
- source: US10634885B2
- example: Embodiment 4, tables 7 and 8 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.315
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
| 1 | 16.485 | 1.3 | 1.773 / 49.9 |  |
| 2 | 3.689 | 1.75 | air |  |
| 3 | 9.928 | 0.7 | 1.531 / 56.0 | asphere |
| 4 | 1.895 | 2.06 | air | asphere |
| 5 | -2.762 | 0.767 | 1.531 / 56.0 | asphere |
| 6 | -9.126 | 0.232 | air | asphere |
| 7 | 7.178 | 1.573 | 1.583 / 30.4 | asphere |
| 8 | -4.261 | 0.39 | air | asphere |
| 9 | infinity | 0.74 | air | stop |
| 10 | 5.264 | 1.825 | 1.619 / 64.1 | asphere |
| 11 | -3.06 | 0.202 | air | asphere |
| 12 | -5.909 | 0.586 | 1.635 / 24.2 | asphere |
| 13 | 1.949 | 3.064 | 1.531 / 56.0 | asphere |
| 14 | -3.24 | 1.356 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 16 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.288E-03 | -1.781E-05 | 2.925E-06 |
| 4 | -1.383 | 1.819E-02 | 2.564E-04 | 3.899E-04 |
| 5 | -0.1752 | -2.054E-03 | 5.497E-04 | 1.558E-04 |
| 6 | 0 | 1.348E-03 | 4.893E-04 | 3.049E-04 |
| 7 | 0 | 1.255E-04 | 2.589E-05 | 1.642E-04 |
| 8 | -2.268 | 3.629E-03 | 2.603E-04 | 0 |
| 10 | 0 | -1.591E-03 | -7.089E-04 | 0 |
| 11 | -0.6476 | -1.661E-03 | -3.537E-04 | 2.145E-05 |
| 12 | -2.277 | -2.898E-03 | 1.939E-05 | 1.529E-04 |
| 13 | -2.277 | 6.531E-03 | -2.106E-03 | 2.742E-04 |
| 14 | -2.277 | 9.064E-04 | 2.415E-05 | 5.772E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.315 | mm | 0.00526 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constants of surfaces 12, 13 and 14 are printed as one and the same number, -2.277. The
  image of this lens is much less sharp than that of the others (about 0.01 mm on the axis), so one
  of the three may be a misprint. They are kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
