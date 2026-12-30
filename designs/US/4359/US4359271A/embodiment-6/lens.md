# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4359271A/embodiment-6
- source: US4359271A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A very short lens for compact 35 mm cameras by Olympus. The negative rear lens with two aspheric
surfaces makes the whole lens shorter than its focal length. It has four elements. The focal length
is 1 mm at f/4.5, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.045595 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.26168 | 0.0971 | 1.60729 / 59.38 | element 1 |
| 2 | 1.1461 | 0.01908 | air |  |
| 3 | -3.39178 | 0.0359 | 1.80518 / 25.43 | element 2 |
| 4 | 0.745 | 0.09119 | air |  |
| 5 | 0.73971 | 0.11 | 1.66446 / 35.83 | element 3 |
| 6 | -1.35693 | 0.0977 | air |  |
| 7 | -0.18434 | 0.0901 | 1.62588 / 35.7 | element 4, asphere |
| 8 | -0.35832 | 0.4348385 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.3145E+00 | -1.0622E+02 | -5.6538E+02 | -4.3456E+03 |
| 8 | 0 | -1.9999E+00 | -3.5279E-01 | -2.1455E+02 | -8.9771E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the second and the third lens, without a distance.
- Aspheric terms A, B, C, D are those of the 4th, 6th, 8th and 10th power (formula 7 of the patent
  is an image; the rays on the axis are sharp with this reading).
- The term printed as D_8 = -4.3456 x 10^3 stands in the row of surface 7 and is D_7.
- The table was read by an AI from the text of the patent and traced before it was taken.
