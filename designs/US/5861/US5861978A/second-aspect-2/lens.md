# Laser scanning optics with a curved mirror and one lens, 136 mm

- lens: US5861978A/second-aspect-2
- source: US5861978A
- example: Second embodiment of second aspect, table 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder, mirror, tilted and decentered
- materials: mirror, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 136.0
- half_field_deg: 45.67
- wavelength_um: 0.78
- reading: AI

## Description

A scanner for a laser printer, by Asahi Optical (Pentax). A curved mirror takes the place of the
scanning lens: it focuses the beam along the scan line. One plastic lens with a strong power
across the scan line images the facet of the turning mirror onto the drum. The mirror sends the
light back at 5 degrees, and the lens is shifted by 2.74 mm to keep the scan line straight. The
table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius. K is the
  usual conic constant (0 is a sphere). For a toroid r = y.
- The field is along y, the direction of the scan line.
- The mirror and the first face of the lens are round about their axes. Toroid: the first radius
  is in the YZ plane (along the scan line), the second in the XZ plane; the curve is turned about
  a line parallel to y.
- The light runs against z after the mirror, so the radii and terms of the lens have the opposite
  sign of those in the patent.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.67 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | even asphere | -263.826 | 0 | mirror | curved mirror |
| 3 | coordinate break |  | -70 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -1000 | -6 | 1.48617 | element 1 |
| 6 | toroid | y: -499.114, x: 22.26 | 0 | air |  |
| 7 | coordinate break |  | -59.31 |  |  |
| 8 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 3.28 | 1.172E-07 | -1.232E-11 | 9.706E-16 |
| 5 | 0 | -8.821E-08 | 3.986E-12 | -2.521E-16 |
| 6 | 0 | 1.1E-07 | -7.402E-12 | 6.23E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -2.5 | 0 | decenter first |
| 3 | 0 | 0 | 0 | -2.5 | 0 | decenter first |
| 4 | -2.74 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 2.74 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line (y) | 136.0 | mm | 0.544 | printed | table 4 |
| h | height of the chief ray on the drum along the scan line | beam at 45.67 deg | 108 | mm | 1 | printed | table 4, half of the scanning width of 216 mm |
| dx | height of the chief ray on the drum across the scan line | beam at 0 deg | -3.67 | mm | 0.2 | printed | table 4, deviation at objective surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- The glass plate of the housing (thickness 2.0, 20.0 mm from the turning mirror) is left out. It
  shifts the focus by 0.7 mm.
- In the patent the light meets the turning mirror 4 degrees out of the plane of the scan, so that
  reflections of the plate miss the drum. The beams of one scan then lie on a flat cone. Here they
  lie in the plane y, z. Traced with the cone, the scan line is straight within 0.04 mm.
- Check with real rays on the cone: the beam lands at 35.5, 70.9, 108.0 mm for 15, 30 and 45.67
  degrees and -3.69 mm beside the axis. Its focus stays within 0.4 mm of the drum along the scan
  line and 2.8 mm across it.
- The table was read by an AI from the text of the patent and traced before it was taken.
