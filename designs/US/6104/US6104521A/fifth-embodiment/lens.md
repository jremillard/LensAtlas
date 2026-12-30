# Laser scanning lens with a toroid that is aspheric across the scan line, 2 elements, 135.39 mm

- lens: US6104521A/fifth-embodiment
- source: US6104521A
- example: Fifth embodiment, table 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135.39
- half_field_deg: 45.67
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), with a very short radius across the
scan line. For small spots the light cone across the scan line must be wide, and then a plain toroid
blurs it. Here the arc across the scan line is not a circle, which makes the focus sharp without a
further lens. The table runs from the turning mirror to the drum.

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
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
  The curves of surfaces 1 and 2 are turned about a line parallel to y. Surface 6 and the one
  before it are turned the other way: the arc across the scan line is turned about a line parallel
  to x with the radius y.
- The arc of surface 6 is z = c x² / (1 + sqrt(1 - c² x²)) + B4 x⁴, with c = 1/-13.56 and the B4
  of the last table.

## System

- Object at infinity.
- Stop: 31.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.67 degrees.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 536.1, x: -50 | 5.46 | 1.48617 | element 1 |
| 2 | toroid | y: -385.76, x: 180.6 | 2 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | toroid | y: infinity, x: -70 | 14.4 | 1.51072 | element 2 |
| 5 | toroid | y: -94.9, x: -13.56 | 0.1 | 1.5135 | plastic layer on element 2 |
| 6 | toroid | y: -95, x: -13.56 | 0 | air |  |
| 7 | coordinate break |  | 131.54 |  |  |
| 8 | sphere | infinity |  |  | image, the drum |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 5.2 | -4.54E-06 | 1.882E-09 | -2.91E-13 |
| 2 | 22 | -3.25E-06 | 7.22E-10 | 0 |

Term across the scan line:

| surface | B4 |
|---|---|
| 6 | 4.0E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.36 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 1.36 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | along the scan line (y) | 135.39 | mm | 0.54 | printed | table 5 |
| h0 | height of the chief ray on the drum along the scan line | beam at 0 deg | -1.0 | mm | 0.1 | printed | table 5, deviation of the image plane |
| h | height of the chief ray on the drum along the scan line, difference to the middle beam | beam at 30 deg | 70.95 | mm | 0.7 | printed | table 5, scanning coefficient 135.5 times the angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In table 5 the radius along the scan line of the first surface is missing. 536.10 is taken from
  table 2: the text and all other numbers of the first lens are the same.
- The stop is the turning mirror (polygon). The light goes straight on here, without the fold.
- Check with real rays: the beam lands at -109.1, -72.0, -36.5, -1.0, 34.5, 69.9, 106.8 mm for
  -45.67, -30, -15, 0, 15, 30 and 45.67 degrees. Its focus stays within 1.4 mm of the drum along
  the scan line and 11 mm across it, with the light starting as a line on the turning mirror.
- The second element is shifted by 1.36 mm along the scan line ("e" in the patent), to balance the
  turning mirror, whose facet moves while it turns. That puts the middle beam 0.96 mm beside the
  middle (printed -1.00).
- The cylinder lens in front of the turning mirror is printed too: radius 17.88 across the scan
  line and flat, thickness 4.00, index 1.51072, 33.50 mm in front of the mirror.
- The aspheric face is made as a thin plastic layer on a glass toroid.
- The table was read by an AI from the text of the patent and traced before it was taken.
