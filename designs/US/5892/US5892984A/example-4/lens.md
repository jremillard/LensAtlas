# Camera lens, 2 elements, 24 mm, f/8

- lens: US5892984A/example-4
- source: US5892984A
- example: EXAMPLE 4 in text.md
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
each other: a front lens with spherical faces and a rear lens with an aspheric rear face. The film
is held in a curve.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.548 | 1.01 | 1.492 / 57.5 | element 1 |
| 2 | 4.236 | 0.79 | air |  |
| 3 | -36.07 | 0.71 | 1.585 / 29.9 | element 2 |
| 4 | -22.87 | 0.1 | air | asphere |
| 5 | infinity | 20.8 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.24221E-04 | 4.70105E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.2 | printed | EXAMPLE 4 in text.md |
| bf | paraxial focus from the last surface |  | 20.8 | mm | 0.2 | printed | EXAMPLE 4 in text.md |
| f1 | focal length of the first lens | d line | 29.77 | mm | 0.2977 | printed | the lines above the table |
| f2 | focal length of the second lens | d line | 103.89 | mm | 1.0389 | printed | the lines above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved: the patent gives the image surface a radius of -105.98 mm (hollow side to the
  front).
- All calculated focal lengths are about 0.5 % longer than printed, because the patent calculated
  with green light (e line) and prints the indices of the d line. With 1.4938, the e line index of
  this plastic, they agree, and the image comes to 20.8 mm behind the last surface of the table, as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
