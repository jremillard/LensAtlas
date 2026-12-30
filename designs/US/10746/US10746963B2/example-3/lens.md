# Camera lens, 8 elements, 18.3 mm, f/2.52, field 76.4 degrees

- lens: US10746963B2/example-3
- source: US10746963B2
- example: Example 3, tables 5 and 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.52
- half_field_deg: 38.2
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
- F-number 2.52 (focal length divided by entrance pupil diameter).
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.69 | 1.6 | 1.61881 / 63.85 | asphere |
| 2 | 10 | 7.02 | air | asphere |
| 3 | -19.394 | 1.2 | 1.49700 / 81.54 |  |
| 4 | -31.344 | 0.1 | air |  |
| 5 | 29.273 | 3.96 | 1.88300 / 40.76 |  |
| 6 | -25.85 | 1 | 1.84666 / 23.78 |  |
| 7 | -64.072 | 4.78 | air |  |
| 8 | infinity | 5.44 | air | stop |
| 9 | 19.818 | 4.45 | 1.88300 / 40.76 |  |
| 10 | -11.751 | 1 | 1.68893 / 31.07 |  |
| 11 | 19.256 | 3.36 | air |  |
| 12 | -11.072 | 1.2 | 1.84666 / 23.78 |  |
| 13 | -27.188 | 0.1 | air |  |
| 14 | 79.6 | 3.9 | 1.82080 / 42.71 |  |
| 15 | -17.988 | 13.497 | air | asphere |
| 16 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 17 | infinity | 0.5004098 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.96377E-05 | 9.21553E-08 | 0 | 0 |
| 2 | -0.59156 | -8.37359E-06 | 3.49291E-07 | -5.31443E-09 | 5.50904E-11 |
| 15 | -0.56176 | 7.5707E-05 | 3.27942E-07 | -1.51207E-09 | 9.93156E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | Example 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 5 mm in place of 5.44 mm in front of
  the second group and 14.422 mm in place of 13.497 mm behind it.
- The fourth order term of surface 2 is printed as 8.37359e-06. With -8.37359e-06 the rays of all
  field angles meet within 0.006 mm; with the printed sign the image is blurred by 0.07 mm at the
  edge. So the sign is changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
