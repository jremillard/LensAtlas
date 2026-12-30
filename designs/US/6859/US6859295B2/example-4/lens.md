# Laser scanning lens with shifted faces, 3 elements, 350 mm line

- lens: US6859295B2/example-4
- source: US6859295B2
- example: Example 4, tables 13 to 16 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder, decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 250
- half_field_deg: 40.11
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Pentax. It has 3 elements, two of them plastic, and writes a
line of 350 mm with a focal length of 250 mm. One face has a different radius across the scan line,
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
- Half field: 40.11 degrees.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 55 | air | stop, turning mirror (polygon) |
| 2 | coordinate break |  | 0 |  |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | even asphere | -172.296 | 7.5 | 1.48617 | element 1, asphere |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | -122.146 | 0 | air | asphere |
| 7 | coordinate break |  | -7.5 |  |  |
| 8 | coordinate break |  | 9.5 |  |  |
| 9 | sphere | infinity | 16 | 1.51072 | element 2 |
| 10 | sphere | -164.18 | 90 | air |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | toroid | y: -544.752, x: 42.976 | 5 | 1.48617 | element 3, asphere |
| 13 | coordinate break |  | 0 |  |  |
| 14 | even asphere | -1283.411 | 0 | air | asphere |
| 15 | coordinate break |  | -5 |  |  |
| 16 | coordinate break |  | 154.127 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.1742E-07 | 2.88406E-11 | 3.66085E-16 |
| 6 | 0 | 1.72283E-08 | 1.03907E-11 | 3.43441E-16 |
| 12 | 0 | 9.07409E-08 | -5.69902E-12 | -2.76542E-19 |
| 14 | 0 | 4.58186E-08 | -4.11101E-12 | -5.04548E-19 |

Change of the curvature across the scan line:

| surface | AS1 | AS2 | AS3 | AS4 | AS6 | AS8 |
|---|---|---|---|---|---|---|
| 12 | -1.42805E-06 | -3.02811E-07 | -5.27633E-12 | -2.95311E-11 | 1.75101E-15 | -4.00509E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | -0 | 0 | 0 | -2 | 0 | decenter first |
| 3 | -2.4 | 0 | 0 | 0 | 0 | decenter first |
| 5 | 3.6 | 0 | 0 | 0 | 0 | decenter first |
| 7 | -1.2 | 0 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 0 | 2 | 0 | decenter first |
| 11 | -0 | 0 | 0 | 0.4 | 0 | decenter first |
| 13 | 1.2 | 0 | 0 | 0 | 0 | decenter first |
| 15 | -1.2 | 0 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 0 | -0.4 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 250 | mm | 1 | printed | text of example 4 |
| h | height of the chief ray on the drum along the scan line | beam at 40.11 deg | 175 | mm | 1.4 | printed | scan width of 350 mm |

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
- Check with real rays from -40.11 to 40.11 degrees: the spot lands within 0.056 mm of the focal
  length times the angle, and the focus along the scan line stays within 0.97 mm of the drum. Across
  it, for a line of light on the mirror, the focus lies between -4.4 and 0.1 mm from the drum.
- Printed for the direction across the scan line: magnification -1.138. The table gives -1.135.
- Printed angles of the middle ray across the scan line: 0.13 degrees in front of the last lens and
  -0.06 behind it. The table gives 0.60 and -0.06. The tilts are printed as "2.00" (it is 2.0
  degrees) and 0.4 degrees.
- A8 of the first face is printed as 3.66085 x 10^-11. No light would reach the drum. With 10^-16
  the spot lands within 0.04 mm of its place over the whole line, so that is used.
- In the table the radius 42.976 across the scan line stands in the row of the second face of the
  first lens. It belongs to the first face of the last lens, which the text calls the only one with
  two radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
