# Laser scanning optics with a curved mirror and one lens, scan width 216 mm

- lens: US5825403A/reference-example
- source: US5825403A
- example: Reference example, tables 3 and 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: even asphere, toroid or cylinder, mirror, tilted and decentered
- materials: mirror, model glass
- configurations: 1
- object: infinity
- half_field_deg: 45.67
- wavelength_um: 0.78
- reading: AI

## Description

A scanner for a laser printer, by Asahi Optical (Pentax). A curved mirror takes the place of the
scanning lens: it focuses the beam along the scan line. One plastic lens images the facet of the
turning mirror onto the drum. The mirror sends the light back at 10 degrees, and the faces of the
lens are shifted across the scan line to keep it straight. The table runs from the turning mirror
to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- Refractive index is at the wavelength of the laser, which the text does not name; 780 nm is
  assumed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius. K is the
  usual conic constant (0 is a sphere). For a toroid r = y.
- The mirror and the first face of the lens are round about their axes. Toroid: the first radius
  is in the YZ plane (along the scan line), the second in the XZ plane; the curve is turned about
  a line parallel to y.
- The light runs against z after the mirror, so the radii and terms of the lens have the opposite
  sign of those in the patent.
- The scan coefficient of 135.5 mm times the angle in radians gives the place on the drum.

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
| 2 | even asphere | -259.884 | 0 | mirror | curved mirror |
| 3 | coordinate break |  | -77.9 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -5000.0 | -4 | 1.48617 | element 1 |
| 6 | toroid | y: -544.306, x: 19.686 | 0 | air |  |
| 7 | coordinate break |  | -51.42 |  |  |
| 8 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 6.0 | 1.3E-07 | -5.5E-12 | 1.96E-16 |
| 5 | 0.0 | -5.62E-08 | -4.02E-12 | 1.59E-16 |
| 6 | 0.0 | 1.17E-07 | -8.63E-12 | 9.1E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -5 | 0 | decenter first |
| 3 | 0 | 0 | 0 | -5 | 0 | decenter first |
| 4 | -2.08 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 2.08 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45.67 deg | 108 | mm | 1 | printed | table 3, half of the scanning width of 216 mm; K = 135.5 |
| h2 | height of the chief ray on the drum along the scan line | beam at 30 deg | 70.95 | mm | 0.7 | printed | table 3, K = 135.5 times the angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- The incoming and the reflected light at the turning mirror are 8 degrees apart, across the plane
  of the scan. The beams of one scan then lie on a flat cone with 4 degrees. Here they lie in the
  plane y, z.
- Check with real rays on the cone: the beam lands at 35.5, 71.0, 108.0 mm for 15, 30 and 45.67
  degrees. Its focus stays within 0.5 mm of the drum along the scan line and 0.2 mm across it. The
  scan line is straight within 0.07 mm.
- The cylinder lens in front of the turning mirror is printed too: radius 55.424 across the scan
  line and flat, thickness 2.00, index 1.48617, 113.00 mm in front of the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
