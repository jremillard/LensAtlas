# Camera lens with room for a converter, 30 mm f/3.6

- lens: US5513042A/table-2a
- source: US5513042A
- example: Table 2a in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3.6
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Lens system with master lens system
and conversion lens". It has 4 elements and 1 aspheric surface. The focal length is 30 mm at f/3.6,
with a half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.126 | 1.616 | 1.734 / 51.05 | element 1 |
| 2 | 16.489 | 1.04 | air |  |
| 3 | -21.617 | 0.815 | 1.84666 / 23.78 | element 2 |
| 4 | 95.464 | 1.489 | air |  |
| 5 | 28.794 | 1.69 | 1.8045 / 39.64 | element 3 |
| 6 | -23.816 | 0.5 | air |  |
| 7 | infinity | 6.798 | air | stop |
| 8 | -5.723 | 1.678 | 1.49154 / 57.82 | element 4, asphere |
| 9 | -9.546 | 14.59037 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.2065 | -1.214E-04 | -1.374E-05 | 7.152E-07 | -2.525E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | Table 2a in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
