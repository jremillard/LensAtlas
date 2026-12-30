# Camera lens, 8 elements, 18.29 mm, f/2.55, field 76.6 degrees

- lens: US10746963B2/example-4
- source: US10746963B2
- example: Example 4, tables 7 and 8 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.29
- f_number: 2.55
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for compact cameras with a large sensor by Ricoh. The table gives the spaces for
distant objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number 2.55 (focal length divided by entrance pupil diameter).
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.274 | 1.2 | 1.61881 / 63.85 | asphere |
| 2 | 9.524 | 5.26 | air | asphere |
| 3 | -15.506 | 0.8 | 1.49700 / 81.54 |  |
| 4 | -47.476 | 0.1 | air |  |
| 5 | 30.115 | 3.84 | 1.88300 / 40.76 |  |
| 6 | -13.728 | 0.7 | 1.84666 / 23.78 |  |
| 7 | -32.069 | 1.1 | air |  |
| 8 | infinity | 6.41 | air | stop |
| 9 | 20.592 | 4.59 | 1.88300 / 40.76 |  |
| 10 | -12.134 | 0.8 | 1.64769 / 33.79 |  |
| 11 | 18.982 | 4.25 | air |  |
| 12 | -10.03 | 1.09 | 1.92286 / 18.90 |  |
| 13 | -19.345 | 0.1 | air |  |
| 14 | 2966.881 | 3.18 | 1.85400 / 40.39 |  |
| 15 | -16.546 | 11.466 | air | asphere |
| 16 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 17 | infinity | 0.4999782 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.51335E-06 | -2.26669E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0.25063 | -4.96155E-05 | 9.77362E-07 | -3.89927E-08 | -3.82203E-10 | 1.87953E-11 | -2.16473E-13 | 0 | 0 |
| 15 | 0 | 1.07649E-04 | -1.45102E-06 | 6.57063E-08 | -1.20942E-09 | 9.40772E-12 | 2.04652E-14 | -7.56483E-16 | 3.26908E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.29 | mm | 0.0732 | printed | Example 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 6.1 mm in place of 6.41 mm in front of
  the second group and 12.393 mm in place of 11.466 mm behind it.
- The space between surface 7 and the stop is printed as 2.10. The printed numbers make the lens 1
  mm too long: the focal length would be 18.45 mm and the length divided by the image height 3.49,
  where the patent prints 18.29 and 3.42. With 1.10 all of them fit. The missing millimeter could
  also lie behind the stop (6.410 and 6.100 printed); the image would be the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
