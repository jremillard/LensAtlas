# Laser scanning lens with shifted faces, 2 elements, 216 mm line

- lens: US6859295B2/example-1
- source: US6859295B2
- example: Example 1, tables 1 to 4 in text.md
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
and this radius changes along it. The faces of the plastic lenses are shifted against each other
across the scan line, which keeps ghost light away without coatings.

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
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36 | air | stop, turning mirror (polygon) |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -108.91 | 8 | 1.48617 | element 1 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -52.082 | 77 | air | asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | toroid | y: -559.494, x: 33.036 | 4 | 1.48617 | element 2, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -665.457 | 0 | air | asphere |
| 10 | coordinate break |  | 123.93 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.88072E-07 | 0 | 0 |
| 7 | 0 | 2.284E-07 | -1.76554E-11 | 7.84947E-16 |
| 9 | 0 | 1.98405E-08 | 0 | 0 |

Change of the curvature across the scan line:

| surface | AS1 | AS2 | AS4 |
|---|---|---|---|
| 7 | -6.40612E-07 | -1.18244E-06 | 1.59207E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -1.8 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 2.6 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -0.2 | 0 | 0 | 0 | 0 | decenter first |
| 8 | -0.3 | 0 | 0 | 0 | 0 | decenter first |
| 10 | -0.3 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | text of example 1 |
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
- Check with real rays from -30.94 to 30.94 degrees: the spot lands within 0.028 mm of the focal
  length times the angle, and the focus along the scan line stays within 0.17 mm of the drum. Across
  it, for a line of light on the mirror, the focus lies between -1.9 and 0.5 mm from the drum.
- Printed for the direction across the scan line: magnification -1.2534. The table gives -1.253.
- Printed angles of the middle ray across the scan line: 0.87 degrees in front of the second lens
  and 0.43 behind it. The table gives 0.87 and 0.32.
- The table was read by an AI from the text of the patent and traced before it was taken.
