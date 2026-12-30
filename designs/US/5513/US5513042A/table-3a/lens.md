# Camera lens with room for a converter, 29.9 mm f/3.6

- lens: US5513042A/table-3a
- source: US5513042A
- example: Table 3a in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.9
- f_number: 3.6
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Lens system with master lens system
and conversion lens". It has 4 elements and 1 aspheric surface. The focal length is 29.9 mm at
f/3.6, with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.584 | 1.431 | 1.88066 / 40.94 | element 1 |
| 2 | 15.326 | 0.98 | air |  |
| 3 | -25.645 | 2.448 | 1.847 / 23.9 | element 2 |
| 4 | 30.168 | 0.776 | air |  |
| 5 | 23.579 | 1.307 | 1.88299 / 40.8 | element 3 |
| 6 | -26.046 | 0.5 | air |  |
| 7 | infinity | 6.834 | air | stop |
| 8 | -6.098 | 2 | 1.49154 / 57.82 | element 4, asphere |
| 9 | -8.962 | 15.6979 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.04241 | -1.003E-05 | -1.469E-05 | 6.892E-07 | -2.017E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.9 | mm | 0.12 | printed | Table 3a in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
