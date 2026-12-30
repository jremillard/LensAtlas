# Camera lens, 7 elements, 18.28 mm, f/2.51, field 76.6 degrees

- lens: US10746963B2/example-1
- source: US10746963B2
- example: Example 1, tables 1 and 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.28
- f_number: 2.51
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
- Stop: surface 7.
- F-number 2.51 (focal length divided by entrance pupil diameter).
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.77 | 1.2 | 1.49700 / 81.54 |  |
| 2 | 8.251 | 5.94 | air |  |
| 3 | -20.537 | 1.2 | 1.48749 / 70.24 | asphere |
| 4 | -96.87 | 0.13 | air |  |
| 5 | 13.535 | 3.62 | 1.77250 / 49.60 |  |
| 6 | -62.66 | 2 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 21.118 | 3.29 | 1.78800 / 47.37 |  |
| 9 | -9.881 | 1 | 1.69895 / 30.13 |  |
| 10 | 18.982 | 3.85 | air |  |
| 11 | -6.605 | 1.22 | 1.84666 / 23.77 |  |
| 12 | -14.621 | 0.1 | air | asphere |
| 13 | -263.01 | 5.44 | 1.85400 / 40.39 |  |
| 14 | -11.149 | 12.838 | air | asphere |
| 15 | infinity | 3.2 | 1.51680 / 64.20 | filter |
| 16 | infinity | 0.5003863 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.88622E-06 | -1.42073E-07 | -3.19806E-09 | 1.97408E-11 |
| 12 | -0.16558 | 1.59985E-04 | 1.84355E-06 | -2.65881E-08 | 1.97333E-10 |
| 14 | -0.21279 | 1.80877E-05 | 1.25436E-07 | 5.41982E-10 | 1.54602E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.28 | mm | 0.0731 | printed | Example 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For an object at a magnification of -1/20 the patent prints 1.78 mm in place of 2 mm in front of
  the second group and 13.811 mm in place of 12.838 mm behind it.
- The fourth order term of surface 3 is printed as -9.88622e-06. With 9.88622e-06 the rays of all
  field angles meet within 0.011 mm; with the printed sign the image is blurred by 0.1 mm at the
  edge. So the sign is changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
