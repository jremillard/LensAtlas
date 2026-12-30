# Camera lens, 6 elements, 148.77 mm, f/4.25

- lens: US4770508A/example-3
- source: US4770508A
- example: Numerical Example 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.77
- f_number: 4.25
- half_field_deg: 20.955
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon with a two-lens converter that swings in behind it and makes the focal length
about 1.5 times as long. The converter has one aspheric surface. It has 6 elements in all. The focal
length is 148.77 mm at f/4.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.955 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.59 | 10.72 | 1.7725 / 49.6 | element 1 |
| 2 | 109.66 | 3.09 | air |  |
| 3 | -158.8 | 5.27 | 1.72151 / 29.2 | element 2 |
| 4 | 32.75 | 3.55 | air |  |
| 5 | 260.16 | 2.05 | 1.58144 / 40.7 | element 3 |
| 6 | 38.41 | 8.58 | 1.8061 / 40.9 | element 4 |
| 7 | -77.98 | 4.21 | air |  |
| 8 | infinity | 5.27 | air | stop |
| 9 | -664.81 | 6.58 | 1.6727 / 32.1 | element 5 |
| 10 | -40.5 | 2.63 | air |  |
| 11 | -35.53 | 3.16 | 1.883 / 40.8 | element 6, asphere |
| 12 | -348.2 | 88.39415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.282E-07 | 2.702E-09 | -7.885E-12 | 1.318E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.77 | mm | 0.595 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 8 are camera lens 1 of the patent with its diaphragm, the last four the converter.
- Aspheric terms A, B, C, D, E are those of the powers 2, 4, 6, 8, 10; A is 0. The aspheric
  departure at the marginal ray that the patent prints (Table 1) follows from them, if its printed
  power of ten, 4.032 x 10^-4, is read as 10^-5.
- The table was read by an AI from the text of the patent and traced before it was taken.
