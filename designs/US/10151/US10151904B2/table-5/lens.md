# Wide-angle lens, 8 elements

- lens: US10151904B2/table-5
- source: US10151904B2
- example: Table 5, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Young Optics from the patent "Optical imaging device". It has 8 elements with 6
aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.31 | 0.65 | 1.883 / 40.7 |  |
| 2 | 5.85 | 2.74 | air |  |
| 3 | 77.14063 | 0.82 | 1.64 / 23.9 | asphere |
| 4 | 4.588471 | 3.31 | air | asphere |
| 5 | -5.17629 | 0.81 | 1.53 / 55.7 | asphere |
| 6 | 8.087694 | 0.83 | air | asphere |
| 7 | 8.93 | 2.87 | 1.923 / 20.9 |  |
| 8 | -10.72 | 2.56 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 6.87 | 2.24 | 1.437 / 95.1 |  |
| 11 | -6.87 | 0.46 | air |  |
| 12 | -5.85 | 0.65 | 1.923 / 20.9 |  |
| 13 | 5.85 | 2.14 | 1.6785 / 55.34 |  |
| 14 | -5.85 | 0.1 | air |  |
| 15 | 5.511203 | 2.45 | 1.53 / 55.7 | asphere |
| 16 | -8.62082 | 1.73 | air | asphere |
| 17 | infinity | 0.8 | 1.516 / 64.1 | plane plate |
| 18 | infinity | 1.707 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.05E-03 | -1.9E-04 | 4.24E-06 | -7.63E-08 | 7.56E-10 | 0 |
| 4 | 0 | 4.746E-03 | 2.16E-04 | -1.07E-06 | -1.21E-06 | 0 | 0 |
| 5 | -8.12377 | 4.597E-03 | -7.9E-04 | 5E-05 | -1.24E-06 | 0 | 0 |
| 6 | 0 | 1.2342E-02 | -1.72E-03 | 1.31E-04 | -4.02E-06 | 0 | 0 |
| 15 | 0 | -1.36E-03 | -5.9E-05 | 7.84E-06 | -5.16E-07 | 0 | 0 |
| 16 | 0 | 9.85E-04 | -1.3E-04 | 1.53E-05 | -6.85E-07 | -2.23E-08 | 1.34E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 14.5 deg | 0.3738 | mm | 0.00224 | printed | Table 11 in text.md |
| ih_2 | image height of the chief ray, magnitude | 50 deg | 1.3466 | mm | 0.00808 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 5 prints the index 1.487 and the Abbe number 70.4 for the lens that starts at surface 10.
  This is a misprint: with them the image lies far from the printed place, with 1.437 and 95.1, the
  glass of the sister lenses, the image lies 1.712 mm behind the last surface (printed 1.707) and
  the printed image heights follow within 0.2 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
