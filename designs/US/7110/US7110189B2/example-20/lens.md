# Camera lens, 3 elements, 26 mm, f/4

- lens: US7110189B2/example-20
- source: US7110189B2
- example: Table 20, photographing lens 200 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 4
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Film Co., Ltd. from the patent "Photographing lens having three lens
element". It has 3 elements and 3 aspheric surfaces. The focal length is 26 mm at f/4, with a half
field of 40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.564 | 2.51 | 1.492 / 57.5 | element 1, asphere |
| 2 | 8.448 | 1.21 | air |  |
| 3 | infinity | 3.02 | air | stop |
| 4 | 47.639 | 4.46 | 1.492 / 57.5 | element 2 |
| 5 | -6.32 | 2.8 | air | asphere |
| 6 | -6.919 | 2 | 1.492 / 57.5 | element 3, asphere |
| 7 | 49.434 | 12.55736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.52531 | -9.91863E-05 | 6.51121E-06 | -6.27405E-07 | 8.8006E-09 |
| 5 | -0.6147 | 5.69094E-04 | 2.95307E-06 | -7.07377E-08 | 8.00919E-10 |
| 6 | -0.48404 | 8.80102E-04 | -1.17835E-06 | -4.34869E-08 | 6.73893E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Table 20, photographing lens 200 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass of the third lens is printed beside surface 7. It belongs to surface 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
