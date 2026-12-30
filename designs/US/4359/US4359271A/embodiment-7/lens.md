# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4359271A/embodiment-7
- source: US4359271A
- example: Embodiment 7 in text.md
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
- Stop: 0.03315 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.21257 | 0.0843 | 1.48749 / 70.15 | element 1 |
| 2 | 0.72602 | 0.01715 | air |  |
| 3 | -0.86105 | 0.02329 | 1.80518 / 25.43 | element 2 |
| 4 | 1.6068 | 0.0663 | air |  |
| 5 | 0.63115 | 0.09676 | 1.60717 / 40.34 | element 3 |
| 6 | -0.46101 | 0.08295 | air |  |
| 7 | -0.16849 | 0.0791 | 1.49109 / 57 | element 4, asphere |
| 8 | -0.72382 | 0.4994414 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.9075E+00 | -7.2806E+01 | -5.6623E+02 | -4.403E+03 |
| 8 | 0 | -2.0997E+00 | 8.5028E+00 | -2.1448E+02 | -8.9763E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the second and the third lens, without a distance.
- Aspheric terms A, B, C, D are those of the 4th, 6th, 8th and 10th power (formula 7 of the patent
  is an image; the rays on the axis are sharp with this reading).
- The table was read by an AI from the text of the patent and traced before it was taken.
