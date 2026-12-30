# Camera lens, 2 elements, 24 mm, f/7.5

- lens: US5892984A/example-3
- source: US5892984A
- example: EXAMPLE 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 7.5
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.812 | 2.114 | 1.492 / 57.5 | element 1 |
| 2 | 7.532 | 0.566 | air |  |
| 3 | infinity | 2 | air | stop |
| 4 | -10.406 | 1.01 | 1.492 / 57.5 | element 2, asphere |
| 5 | -7.6417 | 0.2 | air | asphere |
| 6 | infinity | 19.372 | air | shield plate, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -12.484457 | -1.56111E-03 | -5.23371E-04 |
| 5 | 4.447235 | 1.11805E-03 | -1.50129E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.2 | printed | EXAMPLE 3 in text.md |
| bf | paraxial focus from the last surface |  | 19.372 | mm | 0.2 | printed | EXAMPLE 3 in text.md |
| f1 | focal length of the first lens | d line | 36.62 | mm | 0.3662 | printed | the lines above the table |
| f2 | focal length of the second lens | d line | 51.93 | mm | 0.5193 | printed | the lines above the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient B (A6) of surface 4 is printed as +0.523371 x 10^-3; the negative sign is used:
  with it the light spots are as small as in the other examples at all heights of the picture (20
  micrometers on the axis), with the printed sign they are up to 6 mm wide at the edge.
- The film is curved: the patent gives the image surface a radius of -105.98 mm (hollow side to the
  front).
- All calculated focal lengths are about 0.5 % longer than printed, because the patent calculated
  with green light (e line) and prints the indices of the d line. With 1.4938, the e line index of
  this plastic, they agree, and the image comes to 19.372 mm behind the last surface of the table,
  as printed.
- The patent prints r1 = 5.872. With it F1, F and the image distance are 4 %, 2 % and 3 % too large;
  with 5.812 all three agree with the printed values to 0.2 %. Read as 5.812.
- The table was read by an AI from the text of the patent and traced before it was taken.
