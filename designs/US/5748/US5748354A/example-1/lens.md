# Laser scanner with a curved plastic mirror and one lens, 780 nm

- lens: US5748354A/example-1
- source: US5748354A
- example: The example, tables 1 and 2 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, toroid or cylinder, mirror, tilted, decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 45
- wavelength_um: 0.78
- reading: AI

## Description

A scanner for a laser printer by Asahi Kogaku (Pentax). Where others have two or three lenses behind
the turning mirror, this one has a curved mirror, which works along the scan line, and one plastic
lens, which works across it. The light goes back over the turning mirror. A mirror does not change
with the humidity, as plastic lenses do.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after the mirror.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to the scan line.
- A coordinate break moves the axes for everything after it: first the shift, then the tilt. A
  positive tilt y turns the z axis towards +x.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 50 | air | stop, turning mirror (polygon) |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -261.949 | 0 | mirror | curved mirror, asphere |
| 4 | coordinate break |  | -73.379 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -1723.85 | -6 | 1.48617 | element 1, asphere |
| 7 | toroid | y: -529.136, x: 18.551 | 0 | air | asphere |
| 8 | coordinate break |  | -55.392 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 4.4425 | 1.24534E-07 | -1.00484E-11 | 6.92325E-16 |
| 6 | 4.0977 | -8.67845E-08 | 6.67553E-13 | 5.47529E-17 |
| 7 | 0.0148 | 1.049E-07 | -8.63261E-12 | 2.62647E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 5 | 1.29 | 0 | 0 | 0 | 0 | decenter first |
| 8 | -1.29 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | along the scan line, beam in the middle | 55.392 | mm | 0.5 | printed | table 1 |
| across_im | image distance across the scan line | line of light 22.35 mm behind surface 1 | 55.392 | mm | 2 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror. The beam goes straight on here, although it comes to the
  turning mirror with an angle of 3.5 degrees across the scan line. The mirror sends the light back
  with an angle of 5 degrees; the coordinate breaks before and behind it are half of that.
- Signs behind the mirror are turned: the patent prints radii of 1723.850 and 529.136 along and
  -18.551 across the scan line, seen along the light.
- The powers of ten in table 2 have slipped in the text: they stand in lines of their own, below the
  wrong columns. With 10^-11, 10^-13 and 10^-12 for A6 of the mirror and the two lens faces, and
  10^-16, 10^-17 and 10^-16 for A8, the spot lands within 0.3 mm of 135.4 mm times the angle over 90
  degrees, and the focus stays within 2 mm of the drum in both directions. With the numbers in any
  other order the focus is off by 5 mm and more.
- The lens is set 1.29 mm off the beam across the scan line; the side is only in the figures. The
  beam draws a shallow cone after the turning mirror, because it comes to it at an angle. Calculated
  with that cone, the scan line on the drum is straight within 0.02 mm up to 40 degrees if the shift
  is on the right side, and bends by 0.2 mm if not. So the size of the shift is right.
- Left out: a cylinder lens 95 mm in front of the turning mirror, index 1.51072, 4 mm thick, radius
  of 61.286 mm across the scan line and flat along it, then flat. It makes a line of light 22.35 mm
  behind the turning mirror.
- The scan width and the largest angle are not printed. 45 degrees is a guess from the angle up to
  which the lens is good.
- The table was read by an AI from the text of the patent and traced before it was taken.
