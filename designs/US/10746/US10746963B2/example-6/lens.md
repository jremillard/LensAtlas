# Camera lens, 9 elements, 17 mm, f/2.55, field 80.6 degrees

- lens: US10746963B2/example-6
- source: US10746963B2
- example: Example 6, tables 11 and 12 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.0
- f_number: 2.55
- half_field_deg: 40.3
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
- Half field: 40.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.933 | 1.2 | 1.67790 / 54.89 | asphere |
| 2 | 9.524 | 5.75 | air | asphere |
| 3 | -15.521 | 0.8 | 1.49700 / 81.54 |  |
| 4 | -323.082 | 0.1 | air |  |
| 5 | 27.191 | 3.42 | 1.88300 / 40.76 |  |
| 6 | -12.977 | 0.8 | 1.84666 / 23.78 |  |
| 7 | -35.061 | 2.1 | air |  |
| 8 | infinity | 4.85 | air | stop |
| 9 | 18.941 | 4.32 | 1.88300 / 40.76 |  |
| 10 | -14.601 | 0.8 | 1.58144 / 40.75 |  |
| 11 | 26.05 | 3.46 | air |  |
| 12 | -12.645 | 0.8 | 1.92286 / 18.90 |  |
| 13 | -95.23 | 2.39 | 1.88300 / 40.76 |  |
| 14 | -20.038 | 0.1 | air |  |
| 15 | -217.934 | 1.97 | 1.86400 / 40.58 |  |
| 16 | -28.435 | 11.037 | air | asphere |
| 17 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 18 | infinity | 0.4996446 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.10688E-04 | -1.10007E-06 | 5.03927E-09 | 0 | 0 |
| 2 | 0.14781 | 1.27085E-04 | -1.46445E-06 | 5.59801E-08 | -1.64269E-09 | 1.81646E-11 |
| 16 | 0 | 1.02477E-04 | -1.39868E-07 | 1.33655E-08 | -1.4304E-10 | 5.99267E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17 | mm | 0.068 | printed | Example 6, tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 4.54 mm in place of 4.85 mm in front
  of the second group and 11.888 mm in place of 11.037 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
