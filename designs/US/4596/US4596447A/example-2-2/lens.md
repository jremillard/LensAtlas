# Camera lens, 6 elements, 141.201 mm, f/4.9

- lens: US4596447A/example-2-2
- source: US4596447A
- example: Specific Example 2-2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 141.201
- f_number: 4.9
- half_field_deg: 20.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Conversion type varifocal lens system". It
has 6 elements and 1 aspheric surface. The focal length is 141.201 mm at f/4.9, with a half field of
20.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2 | 10.15 | 1.7725 / 49.6 | element 1 |
| 2 | 99.31 | 4.55 | air |  |
| 3 | -149.5 | 2.45 | 1.80518 / 25.4 | element 2 |
| 4 | 44.54 | 6.91 | air |  |
| 5 | 87.02 | 10.96 | 1.70154 / 41.2 | element 3 |
| 6 | -61.93 | 7.45 | air |  |
| 7 | 339.45 | 7.11 | 1.5927 / 35.3 | element 4 |
| 8 | -20.71 | 2.45 | 1.804 / 46.6 | element 5 |
| 9 | -1866.87 | 3.1 | air |  |
| 10 | infinity | 11.19 | air | stop |
| 11 | -21.6 | 2.45 | 1.49171 / 57.4 | element 6, asphere |
| 12 | -33.69 | 53.099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 2.4534E-05 | 3.7886E-06 | 1.5472E-06 | 4.3182E-07 | -5.7912E-08 | 2.0033E-09 | 2.7239E-10 | -1.1801E-11 | -1.0822E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.201 | mm | 0.565 | printed | Specific Example 2-2 in text.md |
| bf | paraxial focus from the last surface |  | 53.099 | mm | 0.847206 | printed | Specific Example 2-2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the master lens with the supplementary lens put in (surfaces 7 to 9); it makes the focal
  length longer.
- The master lens alone is example 2-1.
- The odd coefficients B1 to B4 of the patent belong to the powers 3, 5, 7 and 9, the coefficients
  A1 to A5 to the powers 2 to 10.
- A1 is a term of the second power, so it changes the focal length: 141.35 mm with it, 141.53 mm
  without.
- The table was read by an AI from the text of the patent and traced before it was taken.
