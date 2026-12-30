# Camera lens, 6 elements, 6.234 mm, f/3.9

- lens: US6833967B2/embodiment-4
- source: US6833967B2
- example: Numerical Embodiment 4 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.234
- f_number: 3.9
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Ka-ushiki from the patent "Lens system and image pickup device having the
same". It has 6 elements and 1 aspheric surface. The focal length is 6.234 mm at f/3.9, with a half
field of 24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.425 | 0.6 | 1.60311 / 60.6 | element 1 |
| 2 | 3.146 | 4.53 | air |  |
| 3 | 4.12 | 1.76 | 1.49171 / 57.4 | element 2, asphere |
| 4 | -5.799 | 1.26 | air |  |
| 5 | infinity | 2.03 | air | stop |
| 6 | -2.441 | 0.6 | 1.84666 / 23.8 | element 3 |
| 7 | 22.473 | 0.17 | air |  |
| 8 | -21.746 | 2.2 | 1.7725 / 49.6 | element 4 |
| 9 | -4.065 | 0.2 | air |  |
| 10 | 10.759 | 2.2 | 1.7725 / 49.6 | element 5 |
| 11 | -16.659 | 3.26 | air |  |
| 12 | infinity | 2.2 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 1.002084 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.288604 | -1.0381E-03 | -4.7442E-05 | -3.32298E-05 | 9.04682E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.234 | mm | 0.0249 | printed | Numerical Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
