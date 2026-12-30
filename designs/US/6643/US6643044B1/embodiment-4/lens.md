# Laser scanner with a curved mirror and one lens, 135.5 mm

- lens: US6643044B1/embodiment-4
- source: US6643044B1
- example: Fourth embodiment, Tables 7 to 9, in text.md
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
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + …, with r the
  radius in the radius cell. It is measured in the plane parallel to the axis.
- Surface 1 is made by turning the curve along the scan line about an axis parallel to it.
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
| 2 | toroid | y: -260.006, x: -133.562 | 0 | mirror |  |
| 3 | coordinate break |  | -80.065 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | toroid | y: 501.598, x: -23 | -6 | 1.48617 |  |
| 6 | even asphere | 2391.219 | 0 | air |  |
| 7 | coordinate break |  | -47.97 |  |  |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 5.4939 | 1.35217E-07 | -9.14366E-12 | 8.37809E-16 |
| 5 | 0 | -6.9701E-08 | -2.97717E-12 | -6.2561E-17 |
| 6 | 0 | 1.17225E-07 | -5.68397E-12 | -3.08669E-16 |

Change of the curvature across the scan line:

| surface | B2 | B4 |
|---|---|---|
| 5 | 2.08089E-06 | -9.85955E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 3 | 0 | 0 | 0 | 2.5 | 0 | decenter first |
| 4 | -5.86 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 5.86 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 47.97 | mm | 1 | printed | Table 7, text.md |
| magnification_t | magnification across the scan line (x) from the turning mirror to the drum |  | -0.7328 |  | 0.02 | printed | Table 10, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- A6 of the first lens surface is printed -2.97717E-12 (the two values of this line stand in mixed
  order in the text). It is taken as +2.97717E-12: then the focus along the scan line stays within
  2.2 mm of the drum and the spot moves evenly to 0.4 %; as printed the focus runs away by more than
  20 mm.
- A8 of the mirror is printed with the power 10^16; 10^-16 is meant.
- The light is turned by 5 degrees at the curved mirror, as printed.
- The lens is moved by -5.86 mm across the scan line; a minus sign is away from the turning mirror.
- In front of the turning mirror stands a cylinder lens that is not in the table: radius 55.424 mm
  across the scan line, 2.000 mm thick, index 1.48617, 113.000 mm from the mirror.
- Traced through the whole system up to 45.7 degrees on both sides (spot at 108.5 mm): along the
  scan line the focus stays within 2.2 mm of the drum. Across it the focus lies between -0.7 and
  +0.2 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.64 and 0.72. The scan line is straight to
  0.33 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
