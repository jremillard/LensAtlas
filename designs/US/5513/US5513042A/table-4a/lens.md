# Camera lens with room for a converter, 29.2 mm f/3.6

- lens: US5513042A/table-4a
- source: US5513042A
- example: Table 4a in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.2
- f_number: 3.6
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Lens system with master lens system
and conversion lens". It has 4 elements and 2 aspheric surfaces. The focal length is 29.2 mm at
f/3.6, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2903 | 2.07 | 1.734 / 51.05 | element 1 |
| 2 | 19.7036 | 0.85 | air |  |
| 3 | -24.949 | 0.8 | 1.84666 / 23.78 | element 2 |
| 4 | 38.5 | 1.54 | air |  |
| 5 | 28.794 | 1.69 | 1.8045 / 39.64 | element 3 |
| 6 | -24.031 | 0.5 | air |  |
| 7 | infinity | 7.25 | air | stop |
| 8 | -5.356 | 0.8 | 1.49154 / 57.82 | element 4, asphere |
| 9 | -8.271 | 13.41373 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.1269 | 4.823E-06 | -7.972E-06 | 4.476E-07 | -9.964E-09 |
| 9 | -0.00632 | 4.925E-06 | 6.883E-08 | 1.205E-10 | -4.261E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.2 | mm | 0.117 | printed | Table 4a in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
