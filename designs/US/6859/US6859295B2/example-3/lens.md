# Laser scanning lens with shifted faces, 2 elements, 216 mm line

- lens: US6859295B2/example-3
- source: US6859295B2
- example: Example 3, tables 9 to 12 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder, decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 30.94
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Pentax. It has 2 elements, two of them plastic, and writes a
line of 216 mm with a focal length of 200 mm. One face has a different radius across the scan line,
and this radius changes along it. The faces of the plastic lenses are shifted and tilted against
each other across the scan line, which keeps ghost light away without coatings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- The curvature across the scan line changes along it: 1/r(y) = 1/r + AS1 y + AS2 y² + AS3 y³ + ….
  Positive y is not the same side as the light source for certain; the patent shows it only in the
  figures.
- A coordinate break moves the axes for everything after it: first the shift, then the tilt. A
  positive tilt y turns the z axis towards +x.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30.94 degrees.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36 | air | stop, turning mirror (polygon) |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -110 | 8 | 1.48617 | element 1 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -52 | 48 | air | asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | toroid | y: -388.881, x: 33.66 | 4 | 1.48617 | element 2, asphere |
| 8 | even asphere | -456.551 | 0 | air | asphere |
| 9 | coordinate break |  | -4 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | coordinate break |  | 157.162 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 9.23017E-07 | 0 | 0 |
| 7 | 0 | 3.44122E-07 | -6.18097E-11 | 5.06095E-15 |
| 8 | 0 | -9.23174E-08 | 0 | 0 |

Change of the curvature across the scan line:

| surface | AS1 | AS2 | AS4 |
|---|---|---|---|
| 7 | -1.23514E-06 | -2.10004E-06 | 3.739E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -2.4 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 3.4 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -0.8 | 0 | 0 | 1.4 | 0 | decenter first |
| 9 | -0 | 0 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 0 | -1.4 | 0 | decenter first |
| 11 | -0.2 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | text of example 3 |
| h | height of the chief ray on the drum along the scan line | beam at 30.94 deg | 108 | mm | 0.86 | printed | scan width of 216 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror. The light goes straight on here, without the fold, and the
  scan angle is the field angle. The patent puts a cylinder lens 62 mm (examples 1 to 3) or 102 mm
  (example 4) in front of the mirror, left out here: it makes a line of light on the mirror, so that
  a tilted facet does no harm.
- The faces of the plastic lenses are shifted across the scan line on purpose, each by its own
  amount, so that light reflected inside the lenses misses the drum. The beam comes in on the axis;
  the shifts bend it.
- Check with real rays from -30.94 to 30.94 degrees: the spot lands within 0.023 mm of the focal
  length times the angle, and the focus along the scan line stays within 0.29 mm of the drum. Across
  it, for a line of light on the mirror, the focus lies between 11.9 and 16.5 mm from the drum.
- Printed for the direction across the scan line: magnification -2.1878. The table gives -2.179. The
  image across the scan line then lies 16.7 mm behind the drum at the middle of the line. A number
  may be misprinted, or the patent accepts it; the printed magnification speaks for the table.
- Printed angles of the middle ray across the scan line: 1.11 degrees in front of the second lens
  and 0.41 behind it. The table gives the same. The tilt of the second lens is printed as "1.40"; it
  is 1.4 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
