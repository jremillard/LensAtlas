# Laser scanning optics with a curved mirror and one lens, scan width 216 mm

- lens: US5825403A/embodiment
- source: US5825403A
- example: Embodiment, tables 1 and 2, in text.md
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
| 2 | even asphere | -258.624 | 0 | mirror | curved mirror |
| 3 | coordinate break |  | -77.9 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 2919.87 | -4 | 1.48617 | element 1 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | toroid | y: -675.893, x: 19.366 | 0 | air |  |
| 8 | coordinate break |  | -51.4 |  |  |
| 9 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 5.98 | 1.369E-07 | -9.441E-12 | 1.045E-15 |
| 5 | -0.033 | -1.157E-07 | 2.515E-12 | 1.125E-16 |
| 7 | 0.769 | 8.094E-08 | -6.832E-12 | 3.495E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -5 | 0 | decenter first |
| 3 | 0 | 0 | 0 | -5 | 0 | decenter first |
| 4 | -0.326 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -1.66 | 0 | 0 | 0 | 0 | decenter first |
| 8 | 1.986 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height of the chief ray on the drum along the scan line | beam at 45.67 deg | 108 | mm | 1 | printed | table 1, half of the scanning width of 216 mm; K = 135.5 |
| h2 | height of the chief ray on the drum along the scan line | beam at 30 deg | 70.95 | mm | 0.7 | printed | table 1, K = 135.5 times the angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- The incoming and the reflected light at the turning mirror are 8 degrees apart, across the plane
  of the scan. The beams of one scan then lie on a flat cone with 4 degrees. Here they lie in the
  plane y, z.
- Check with real rays on the cone: the beam lands at 35.5, 71.0, 108.1 mm for 15, 30 and 45.67
  degrees. Its focus stays within 1.0 mm of the drum along the scan line and 2.3 mm across it. The
  scan line is straight within 0.10 mm.
- The cylinder lens in front of the turning mirror is printed too: radius 55.424 across the scan
  line and flat, thickness 2.00, index 1.48617, 113.00 mm in front of the mirror.
- A4 of surface 7 is printed -8.094E-7. It is corrected here to -8.094E-8: as printed, the light
  is reflected back inside the lens before 45 degrees and the focus is 20 mm off at 30 degrees;
  with -8.094E-8 it stays within 0.5 mm. The reference example has -1.17E-7.
- The distance from the lens to the drum is missing in the table. 51.4 mm is where parallel light
  comes together.
- The lens has a small curvature of the field across the scan line on purpose: the wider beam at
  the ends of the scan then gives a spot of the same size.
- The table was read by an AI from the text of the patent and traced before it was taken.
