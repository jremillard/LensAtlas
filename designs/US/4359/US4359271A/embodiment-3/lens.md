# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4359271A/embodiment-3
- source: US4359271A
- example: Embodiment 3 in text.md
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
- Stop: 0.036055 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.23506 | 0.08857 | 1.56873 / 63.16 | element 1 |
| 2 | 0.86846 | 0.01822 | air |  |
| 3 | -2.16574 | 0.04106 | 1.80518 / 25.43 | element 2 |
| 4 | 0.82966 | 0.07211 | air |  |
| 5 | 0.70363 | 0.1003 | 1.60717 / 40.34 | element 3 |
| 6 | -0.85755 | 0.09114 | air |  |
| 7 | -0.16744 | 0.08537 | 1.49109 / 57 | element 4, asphere |
| 8 | -0.41642 | 0.4533002 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.1779E+00 | -2.3246E+02 | -5.644E+02 | -4.2459E+03 |
| 8 | 0 | -2.2325E+00 | -1.4618E+01 | -2.1463E+02 | -8.9779E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the second and the third lens, without a distance.
- Aspheric terms A, B, C, D are those of the 4th, 6th, 8th and 10th power (formula 7 of the patent
  is an image; the rays on the axis are sharp with this reading).
- The patent prints d1 = 8.857 x 10^2; the exponent has lost its minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
