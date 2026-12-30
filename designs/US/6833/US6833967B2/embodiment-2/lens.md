# Camera lens, 6 elements, 4.502 mm, f/3.9

- lens: US6833967B2/embodiment-2
- source: US6833967B2
- example: Numerical Embodiment 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.502
- f_number: 3.9
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Ka-ushiki from the patent "Lens system and image pickup device having the
same". It has 6 elements and 1 aspheric surface. The focal length is 4.502 mm at f/3.9, with a half
field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.269 | 0.6 | 1.51633 / 64.1 | element 1 |
| 2 | 2.647 | 3.89 | air |  |
| 3 | 5.079 | 1.7 | 1.6097 / 57.8 | element 2 |
| 4 | -5.083 | 1.37 | air | asphere |
| 5 | infinity | 1.64 | air | stop |
| 6 | -3.259 | 0.6 | 1.84666 / 23.8 | element 3 |
| 7 | 8.29 | 0.16 | air |  |
| 8 | 54.921 | 2.2 | 1.804 / 46.6 | element 4 |
| 9 | -4.127 | 0.2 | air |  |
| 10 | 14.36 | 2.2 | 1.7725 / 49.6 | element 5 |
| 11 | -13.003 | 1.65 | air |  |
| 12 | infinity | 2.2 | 1.51633 / 64.1 | element 6 |
| 13 | infinity | 1.005704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -7.9573 | -4.46688E-03 | 4.4011E-04 | -6.16769E-05 | 1.4226E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.502 | mm | 0.018 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
