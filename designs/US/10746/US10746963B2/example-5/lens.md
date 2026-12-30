# Camera lens, 9 elements, 18.3 mm, f/2.56, field 76.4 degrees

- lens: US10746963B2/example-5
- source: US10746963B2
- example: Example 5, tables 9 and 10 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 2.56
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
- F-number 2.56 (focal length divided by entrance pupil diameter).
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.09 | 1.2 | 1.61881 / 63.85 |  |
| 2 | 9.524 | 4.83 | air | asphere |
| 3 | -18.555 | 0.8 | 1.49700 / 81.54 |  |
| 4 | -331.232 | 0.1 | air |  |
| 5 | 24.844 | 3.14 | 1.88300 / 40.76 |  |
| 6 | -16.981 | 0.8 | 1.84666 / 23.78 |  |
| 7 | -57.153 | 2.1 | air |  |
| 8 | infinity | 4.58 | air | stop |
| 9 | 19.843 | 4.51 | 1.88300 / 40.76 |  |
| 10 | -13.62 | 0.8 | 1.62004 / 36.26 |  |
| 11 | 29.999 | 3.43 | air |  |
| 12 | -12.853 | 0.8 | 1.84666 / 23.78 |  |
| 13 | 62.695 | 3.26 | 1.88300 / 40.76 |  |
| 14 | -21.946 | 0.1 | air |  |
| 15 | -166.052 | 2.13 | 1.85400 / 40.39 |  |
| 16 | -26.786 | 12.438 | air | asphere |
| 17 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 18 | infinity | 0.4999131 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.19254 | 2.29237E-05 | 1.87839E-07 | 1.69982E-08 | -4.09939E-10 | 5.19254E-12 |
| 16 | 0 | 8.53049E-05 | -1.65776E-07 | 1.06167E-08 | -1.01522E-10 | 4.07983E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | Example 5, tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 4.25 mm in place of 4.58 mm in front
  of the second group and 13.353 mm in place of 12.438 mm behind it.
- The conic constant of surface 2 is printed as 0.19254. It is used as -0.19254: the text has lost
  minus signs in this patent, and of all combinations of signs only the one with the three changes
  told here gives a sharp image, 0.006 mm in place of 0.9 mm at the edge.
- The tenth order term of surface 2 is printed as 4.09939e-10. It is used as -4.09939e-10: the text
  has lost minus signs in this patent, and of all combinations of signs only the one with the three
  changes told here gives a sharp image, 0.006 mm in place of 0.9 mm at the edge.
- The sixth order term of surface 16 is printed as 1.65776e-07. It is used as -1.65776e-07: the text
  has lost minus signs in this patent, and of all combinations of signs only the one with the three
  changes told here gives a sharp image, 0.006 mm in place of 0.9 mm at the edge.
- The table was read by an AI from the text of the patent and traced before it was taken.
