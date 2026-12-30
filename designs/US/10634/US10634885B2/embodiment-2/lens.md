# Wide-angle camera lens, 7 elements, 1.457 mm, f/2, field 194 degrees

- lens: US10634885B2/embodiment-2
- source: US10634885B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.457
- f_number: 2.0
- half_field_deg: 97.0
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
- Half field: 97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16 | 1.3 | 1.773 / 49.9 |  |
| 2 | 3.9 | 1.375 | air |  |
| 3 | 3.5 | 0.7 | 1.531 / 56.0 | asphere |
| 4 | 1.28 | 2.16 | air | asphere |
| 5 | -2.4 | 0.51 | 1.531 / 56.0 | asphere |
| 6 | -9.1 | 0.11 | air | asphere |
| 7 | 10.7 | 1.26 | 1.847 / 24.0 |  |
| 8 | -5.1 | 0.1 | air |  |
| 9 | infinity | 0.09 | air | stop |
| 10 | 3.67 | 1.42 | 1.531 / 56.0 | asphere |
| 11 | -3.24 | 0.1 | air | asphere |
| 12 | -8 | 0.6 | 1.635 / 24.2 | asphere |
| 13 | 1.23 | 4.39 | 1.531 / 56.0 | asphere |
| 14 | -2.085 | 1.283 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.1 | filter or cover glass |
| 16 | infinity | 0.125 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.6E-03 | -2.96E-02 | 3.7E-03 | 1.37E-03 | -7E-05 | -6.06E-05 |
| 4 | -0.55 | 5.34E-03 | -2.89E-02 | -4.71E-02 | 5.67E-02 | -3.13E-02 | 6.68E-03 |
| 5 | -0.37 | 0 | -1.4E-02 | 0 | 5.04E-03 | 0 | -7.4E-04 |
| 6 | 0 | 0 | -8.69E-03 | 0 | 5.75E-03 | 0 | -3.53E-04 |
| 10 | 0 | 0 | -4.21E-03 | 0 | 1.47E-03 | 0 | -8.25E-04 |
| 11 | -1.45 | 0 | -4.9E-03 | 0 | -2.22E-03 | 0 | -7.79E-04 |
| 12 | 0 | 0 | -2.16E-02 | 0 | -2.61E-03 | 0 | -4.5E-04 |
| 13 | -1.2 | 0 | -7.6E-03 | 0 | 6.32E-03 | 0 | -6.31E-04 |
| 14 | -2.85 | 0 | -3.7E-03 | 0 | 1.08E-04 | 0 | -1.49E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.457 | mm | 0.00583 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
