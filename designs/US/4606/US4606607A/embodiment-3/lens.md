# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4606607A/embodiment-3
- source: US4606607A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system with a short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.8, with
a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3 | 0.084 | 1.6968 / 55.52 | element 1 |
| 2 | 0.585 | 0.035 | air |  |
| 3 | -1.698 | 0.025 | 1.84666 / 23.88 | element 2, asphere |
| 4 | 0.907 | 0.071 | air |  |
| 5 | 0.574 | 0.116 | 1.53256 / 45.91 | element 3 |
| 6 | -0.442 | 0.172 | air |  |
| 7 | -0.209 | 0.06 | 1.49109 / 57 | element 4, asphere |
| 8 | -0.657 | 0.4304684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.412E+00 | -2.805E+01 | 7.508E+02 | -1.509E+04 |
| 7 | 0 | -2.987E+00 | 3.732E+02 | -1.468E+04 | 2.734E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1. The asphere is printed as the spherical term plus A_2 to
  A_10; A_2 is zero, the conic constant is zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
