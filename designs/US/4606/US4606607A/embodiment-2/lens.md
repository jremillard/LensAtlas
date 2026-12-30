# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4606607A/embodiment-2
- source: US4606607A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system with a short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.8, with
a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.315 | 0.108 | 1.741 / 52.68 | element 1 |
| 2 | 0.547 | 0.029 | air |  |
| 3 | -1.703 | 0.023 | 1.84666 / 23.88 | element 2, asphere |
| 4 | 0.984 | 0.07 | air |  |
| 5 | 0.566 | 0.116 | 1.51742 / 52.41 | element 3 |
| 6 | -0.456 | 0.177 | air |  |
| 7 | -0.211 | 0.05 | 1.48749 / 70.15 | element 4, asphere |
| 8 | -0.563 | 0.4223325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.143E+00 | -3.757E+01 | 1.263E+03 | -2.275E+04 |
| 7 | 0 | -3.199E+00 | 3.664E+02 | -1.348E+04 | 2.35E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1. The asphere is printed as the spherical term plus A_2 to
  A_10; A_2 is zero, the conic constant is zero.
- The coefficient A_8 of surface 7 is printed as 1.348 x 10^4 in the description and as -1.348 x
  10^4 in the claim. The claim is right: all the other embodiments have a negative sign, and the
  edge of the bundle is then as sharp as in them.
- The table was read by an AI from the text of the patent and traced before it was taken.
