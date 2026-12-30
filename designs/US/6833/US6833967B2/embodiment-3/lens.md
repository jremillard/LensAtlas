# Camera lens, 6 elements, 5.501 mm, f/3.9

- lens: US6833967B2/embodiment-3
- source: US6833967B2
- example: Numerical Embodiment 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.501
- f_number: 3.9
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Ka-ushiki from the patent "Lens system and image pickup device having the
same". It has 6 elements and 1 aspheric surface. The focal length is 5.501 mm at f/3.9, with a half
field of 27 degrees.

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
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.628 | 0.6 | 1.51633 / 64.1 | element 1 |
| 2 | 2.655 | 3.71 | air |  |
| 3 | 4.907 | 1.77 | 1.58313 / 59.4 | element 2 |
| 4 | -5.304 | 1.5 | air | asphere |
| 5 | infinity | 1.73 | air | stop |
| 6 | -3.304 | 0.6 | 1.84666 / 23.8 | element 3 |
| 7 | 9.127 | 0.24 | air |  |
| 8 | 96.618 | 2.2 | 1.804 / 46.6 | element 4 |
| 9 | -4.948 | 0.2 | air |  |
| 10 | 11.761 | 2.2 | 1.7725 / 49.6 | element 5 |
| 11 | -13.971 | 2.27 | air |  |
| 12 | infinity | 2.2 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 1.006418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -8.20862 | -4.58124E-03 | 5.16377E-04 | -5.40431E-05 | 3.94434E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.501 | mm | 0.022 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
