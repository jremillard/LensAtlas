# Camera lens, 3 elements, 25 mm, f/1.7

- lens: US3967884A/example-1
- source: US3967884A
- example: Example I in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.7
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: AI

## Description

A fast triplet by Eastman Kodak from the patent "Three element objective lens". All three lenses are
of glass with a very high index, about 2, and two surfaces are aspheric, one of them a hyperboloid.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.506 | 6 | 2.0194 / 34.21 | element 1 |
| 2 | 36.338 | 1.21 | air | asphere |
| 3 | -185.19 | 1.2 | 1.90893 / 19.31 | element 2 |
| 4 | 9.4853 | 1.34 | air | asphere |
| 5 | 25.258 | 6 | 2.0194 / 34.21 | element 3 |
| 6 | -25.258 | 16.49613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0 | 1.2283E-04 |
| 4 | -1.6218 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Example I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length of 15.750 mm is that of the lenses and spaces, and follows from the
  table.
- Field: 23.7 degrees, as printed.
- Stop: the text says that the diaphragm is behind the lens; S3 = 0.500 behind the last surface is
  taken as its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
