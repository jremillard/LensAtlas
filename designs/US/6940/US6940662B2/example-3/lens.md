# Camera lens, 5 elements, 5.1 mm, f/2.8

- lens: US6940662B2/example-3
- source: US6940662B2
- example: Example 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 2.8
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and camera having the same". It
has 5 elements and 1 aspheric surface. The focal length is 5.1 mm at f/2.8, with a half field of
28.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.064 | 0.6 | 1.60311 / 60.6 | element 1 |
| 2 | 4.156 | 3.9 | air |  |
| 3 | 10.475 | 1.6 | 1.804 / 46.6 | element 2 |
| 4 | -10.553 | 1.87 | air |  |
| 5 | infinity | 2.16 | air | stop |
| 6 | -3.957 | 0.7 | 1.84666 / 23.9 | element 3 |
| 7 | 27.657 | 0.12 | air |  |
| 8 | -736.502 | 2 | 1.7725 / 49.6 | element 4 |
| 9 | -4.385 | 0.2 | air |  |
| 10 | 7.236 | 2.4 | 1.58313 / 59.4 | element 5 |
| 11 | -37.379 | 2.89 | air | asphere |
| 12 | infinity | 2.5 | 1.51633 / 64.1 | plate |
| 13 | infinity | 1.037901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1006.82 | -8.0553E-04 | 2.41849E-04 | -2.17739E-05 | 9.7358E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.0204 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
