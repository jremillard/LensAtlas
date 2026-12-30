# Lens of a tiny video camera, 3 elements, f/2

- lens: US5274456A/table-4
- source: US5274456A
- example: Tables 4 and 5
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.0
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

Three plastic lenses stacked on a picture sensor, for a door or monitor camera without shutter and
diaphragm. All lengths are for a focal length of 1 mm and can be scaled; the camera has 5 to 8 mm.
From the patent "Semiconductor device and video camera unit using it and their manufacturing
method".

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
- Half field: 22.5 degrees.
- Image plane: the last thickness is the paraxial image distance. The patent prints 0.42.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.067 | 0.372 | 1.492 / 56 | plastic |
| 2 | -2.572 | 0.211 | air |  |
| 3 | -0.372 | 0.267 | 1.492 / 56 | plastic, asphere |
| 4 | -0.368 | 0.295 | air |  |
| 5 | 0.473 | 0.211 | 1.492 / 56 | plastic, asphere |
| 6 | 0.55 | 0.4159 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.6524E-03 | 3.9891E-04 | -5.195E-05 | 2.3457E-05 |
| 5 | 0 | 3.4555E-03 | 8.3953E-04 | -2.5228E-04 | 2.1174E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.02 | printed | foot of Table 4 |
| bf | back focus |  | 0.42 | mm | 0.006 | printed | foot of Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The camera has no diaphragm.
- From the table the focal length is 1.013 and the back focus 0.416. The patent prints both with two
  digits only.
- The coefficients may belong to another length unit: they are so small that they hardly change the
  faces at this size.
- Table 1, a lens of 4 elements, is left out: with the printed radii the light is not collected at
  all.
- The table was read by an AI from the text of the patent and traced before it was taken.
