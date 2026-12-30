# Camera lens, 7 elements, 18.29 mm, f/2.52, field 76.4 degrees

- lens: US10746963B2/example-2
- source: US10746963B2
- example: Example 2, tables 3 and 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.29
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
- Stop: surface 7.
- F-number 2.52 (focal length divided by entrance pupil diameter).
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.45 | 1.6 | 1.55332 / 71.68 | asphere |
| 2 | 7.261 | 10.79 | air | asphere |
| 3 | -30.101 | 1.2 | 1.59551 / 39.24 |  |
| 4 | 460.622 | 0.1 | air |  |
| 5 | 23.157 | 2.62 | 1.77250 / 49.60 |  |
| 6 | -34.926 | 2 | air |  |
| 7 | infinity | 5.72 | air | stop |
| 8 | 23.704 | 3.8 | 1.88300 / 40.76 |  |
| 9 | -14.944 | 1 | 1.69895 / 30.13 |  |
| 10 | 21.363 | 3.08 | air |  |
| 11 | -11.593 | 1.22 | 1.92286 / 18.90 |  |
| 12 | -19.415 | 0.1 | air |  |
| 13 | 345.929 | 3.41 | 1.82080 / 42.71 |  |
| 14 | -19.332 | 15.804 | air | asphere |
| 15 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 16 | infinity | 0.499762 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.15383E-04 | 2.38416E-07 | -1.86497E-09 | 0 |
| 2 | -0.71833 | -1.17671E-05 | 9.43499E-07 | -4.64708E-09 | 7.05861E-11 |
| 14 | -0.28312 | 6.41382E-05 | 2.15787E-07 | -6.04112E-10 | 5.13609E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.29 | mm | 0.0732 | printed | Example 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 5.37 mm in place of 5.72 mm in front
  of the second group and 16.74 mm in place of 15.804 mm behind it.
- The radius of surface 13 is printed as -345.929. With +345.929 the focal length is 18.290 mm as
  printed and the image falls 0.5 mm behind the filter as in the other examples; with the minus sign
  the focal length is 19.93 mm.
- The sixth order term of surface 14 is printed as 2.15787E-5. With E-7, the size it has in the
  other examples, the rays meet; with E-5 they miss the image by many millimeters.
- The eighth order term of surface 1 is printed as 1.86497e-09. With -1.86497e-09 the rays of all
  field angles meet within 0.005 mm; with the printed sign the image is blurred by 3 mm at the edge.
  So the sign is changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
