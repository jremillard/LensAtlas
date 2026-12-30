# Laser scanner with a curved mirror and one lens, 135.5 mm

- lens: US6643044B1/embodiment-1
- source: US6643044B1
- example: First embodiment, Tables 1 and 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder, mirror, tilted
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 45.7
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a laser printer, by Pentax: a curved mirror that gives nearly all the power
along the scan line, and a long plastic lens that mostly works across it. The mirror sends the light
back above the turning mirror (polygon), so the scanner is short. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Surfaces 1, 2, 3 are made by turning the curve along the scan line about an axis parallel to it.
- After the mirror the light runs against z. So thicknesses and the radii of the lenses behind the
  mirror have the other sign than in the patent, and so do their aspheric terms.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about y. A positive tilt about y turns the z axis towards +x. Its thickness follows the new z
  axis.

## System

- Object at infinity.
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.7 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | toroid | y: -261.191, x: -176.137 | 0 | mirror |  |
| 3 | coordinate break |  | -87.458 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | toroid | y: 759.241, x: -16.025 | -6 | 1.48617 |  |
| 6 | toroid | y: -2526.391, x: -103.495 | 0 | air |  |
| 7 | coordinate break |  | -40.642 |  |  |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 5.0974 | 1.17052E-07 | -6.54853E-12 | 6.86559E-16 |
| 5 | 0 | -5.36095E-08 | 2.84293E-12 | 7.8536E-17 |
| 6 | 0 | 1.14932E-07 | -5.76236E-13 | 1.2253E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 3 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 4 | -2.69 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 2.69 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 40.642 | mm | 1 | printed | Table 1, text.md |
| magnification_t | magnification across the scan line (x) from the turning mirror to the drum |  | -0.5134 |  | 0.02 | printed | Table 10, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- In the text the aspheric terms of the two lens surfaces stand in mixed order. A6 of surface 2 is
  taken as -2.84293E-12 and A8 of surface 2 as -7.8536E-17 (signs of the patent): with this order
  the focus along the scan line stays on the drum over the whole scan and the spot moves evenly to
  0.3 %, with the others the focus runs away by 4 to 30 mm.
- A8 of the mirror is printed with the power 10^16; 10^-16 is meant.
- The light is turned by 5 degrees at the curved mirror, as printed.
- The lens is moved by -2.69 mm across the scan line; a minus sign is away from the turning mirror.
- In front of the turning mirror stands a cylinder lens that is not in the table: radius 55.424 mm
  across the scan line, 2.000 mm thick, index 1.48617, 113.000 mm from the mirror.
- Traced through the whole system up to 45.7 degrees on both sides (spot at 108.4 mm): along the
  scan line the focus stays within 1.9 mm of the drum. Across it the focus lies between -0.1 and
  +0.4 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.48 and 0.51. The scan line is straight to
  0.23 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
