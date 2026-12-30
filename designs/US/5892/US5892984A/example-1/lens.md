# Camera lens, 2 elements, 24 mm, f/8

- lens: US5892984A/example-1
- source: US5892984A
- example: EXAMPLE 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fuji for a camera that is sold with its film and used once. Two plastic lenses bent toward
each other: a front lens with spherical faces and a rear lens with two aspheric faces. The film is
held in a curve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.101 | 1.08 | 1.492 / 57.5 | element 1 |
| 2 | 4.864 | 0.68 | air |  |
| 3 | infinity | 0.45 | air | shield plate |
| 4 | -9.49675 | 0.78 | 1.492 / 57.5 | element 2, asphere |
| 5 | -7.36004 | 0.1 | air | asphere |
| 6 | infinity | 21.284 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0.035416 | -2.42458E-03 | 3.13087E-04 |
| 5 | -0.063398 | -1.68638E-03 | 5.35723E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.2 | printed | EXAMPLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 21.284 | mm | 0.2 | printed | EXAMPLE 1 in text.md |
| f1 | focal length of the first lens | d line | 36.07 | mm | 0.3607 | printed | the lines above the table |
| f2 | focal length of the second lens | d line | 59.11 | mm | 0.5911 | printed | the lines above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved: the patent gives the image surface a radius of -105.98 mm (hollow side to the
  front).
- All calculated focal lengths are about 0.5 % longer than printed, because the patent calculated
  with green light (e line) and prints the indices of the d line. With 1.4938, the e line index of
  this plastic, they agree, and the image comes to 21.284 mm behind the last surface of the table,
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
