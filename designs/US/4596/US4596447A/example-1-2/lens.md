# Camera lens, 7 elements, 146.522 mm, f/4.9

- lens: US4596447A/example-1-2
- source: US4596447A
- example: Specific Example 1-2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 146.522
- f_number: 4.9
- half_field_deg: 20.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Conversion type varifocal lens system". It
has 7 elements and 1 aspheric surface. The focal length is 146.522 mm at f/4.9, with a half field of
20.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.98 | 9.79 | 1.7725 / 49.6 | element 1 |
| 2 | 90.1 | 4.12 | air |  |
| 3 | -148.21 | 2.54 | 1.80518 / 25.4 | element 2 |
| 4 | 48.14 | 8.16 | air |  |
| 5 | 87.26 | 7.69 | 1.70154 / 41.2 | element 3 |
| 6 | -66.72 | 7.65 | air |  |
| 7 | 131 | 7.47 | 1.5927 / 35.3 | element 4 |
| 8 | -21.41 | 2.54 | 1.804 / 46.6 | element 5 |
| 9 | 51.83 | 0.25 | air |  |
| 10 | 35.62 | 3.22 | 1.49831 / 65 | element 6 |
| 11 | 220.05 | 0.89 | air |  |
| 12 | infinity | 14.23 | air | stop |
| 13 | -21.66 | 2.54 | 1.49171 / 57.4 | element 7, asphere |
| 14 | -33.536 | 52.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 13 | 0 | -1.8634E-05 | 3.0483E-06 | 3.9056E-07 | -3.2473E-08 | -1.0389E-09 | 2.0886E-10 | -7.6774E-12 | 3.9298E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 146.522 | mm | 0.586 | printed | Specific Example 1-2 in text.md |
| bf | paraxial focus from the last surface |  | 52.392 | mm | 0.879132 | printed | Specific Example 1-2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the master lens with the supplementary lens put in (surfaces 7 to 11); it makes the focal
  length longer.
- The master lens alone is example 1-1.
- The odd coefficients B1 to B4 of the patent belong to the powers 3, 5, 7 and 9, the coefficients
  A1 to A5 to the powers 2 to 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
