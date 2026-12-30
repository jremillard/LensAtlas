# Laser scanning lens with shifted faces, 2 elements, 216 mm line

- lens: US6859295B2/example-2
- source: US6859295B2
- example: Example 2, tables 5 to 8 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder, decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145
- half_field_deg: 42.68
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Pentax. It has 2 elements, two of them plastic, and writes a
line of 216 mm with a focal length of 145 mm. One face has a different radius across the scan line,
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
- Half field: 42.68 degrees.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27 | air | stop, turning mirror (polygon) |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -230.722 | 12 | 1.51921 | element 1 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -52.292 | 50 | air | asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -172.538 | 4 | 1.48617 | element 2, asphere |
| 8 | coordinate break |  | 0 |  |  |
| 9 | toroid | y: -368.504, x: -20.55 | 0 | air | asphere |
| 10 | coordinate break |  | 88.244 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 1.1641E-06 | -2.48856E-10 | 3.03089E-14 | 0 | 0 | 0 |
| 7 | 0 | 1.29114E-06 | -2.49873E-10 | 0 | 0 | 0 | 0 |
| 9 | 0 | 5.70292E-07 | -8.55077E-11 | -2.24545E-14 | 1.81613E-18 | 1.21412E-22 | -3.18196E-26 |

Change of the curvature across the scan line:

| surface | AS1 | AS2 | AS4 | AS6 | AS8 |
|---|---|---|---|---|---|
| 9 | 5.77165E-06 | 8.02298E-06 | -1.84442E-09 | 1.81123E-13 | -6.00877E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -0.1 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 2.1 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -1.7 | 0 | 0 | 0 | 0 | decenter first |
| 8 | -0.1 | 0 | 0 | 0 | 0 | decenter first |
| 10 | -0.2 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 145 | mm | 0.58 | printed | text of example 2 |
| h | height of the chief ray on the drum along the scan line | beam at 42.68 deg | 108 | mm | 0.86 | printed | scan width of 216 mm |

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
- Check with real rays from -42.68 to 42.68 degrees: the spot lands within 0.054 mm of the focal
  length times the angle, and the focus along the scan line stays within 0.71 mm of the drum. Across
  it, for a line of light on the mirror, the focus lies between -3.2 and 0.3 mm from the drum.
- Printed for the direction across the scan line: magnification -1.1997. The table gives -1.209.
- Printed angles of the middle ray across the scan line: 1.15 degrees in front of the second lens
  and 0.10 behind it. The table gives 1.15 and 0.09.
- The table was read by an AI from the text of the patent and traced before it was taken.
