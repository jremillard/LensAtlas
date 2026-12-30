# Camera lens, 6 elements, 5 mm, f/3.9

- lens: US6833967B2/embodiment-1
- source: US6833967B2
- example: Numerical Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 3.9
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Ka-ushiki from the patent "Lens system and image pickup device having the
same". It has 6 elements and 1 aspheric surface. The focal length is 5 mm at f/3.9, with a half
field of 29.2 degrees.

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
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.406 | 0.6 | 1.51633 / 64.1 | element 1 |
| 2 | 2.866 | 4.5 | air |  |
| 3 | 5.898 | 1.7 | 1.6968 / 55.5 | element 2 |
| 4 | -6.979 | 1.34 | air | asphere |
| 5 | infinity | 1.71 | air | stop |
| 6 | -3.03 | 0.6 | 1.84666 / 23.8 | element 3 |
| 7 | 10.297 | 0.16 | air |  |
| 8 | -867.093 | 2.2 | 1.804 / 46.6 | element 4 |
| 9 | -4.268 | 0.2 | air |  |
| 10 | 9.319 | 2.2 | 1.7725 / 49.6 | element 5 |
| 11 | -21.805 | 1.75 | air |  |
| 12 | infinity | 2.2 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 1.002382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -19.3134 | -6.10087E-03 | 9.2091E-04 | -6.7486E-05 | -5.63505E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
