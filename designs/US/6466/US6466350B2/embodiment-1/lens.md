# Laser scanner with a curved mirror and one lens, 135.5 mm

- lens: US6466350B2/embodiment-1
- source: US6466350B2
- example: Embodiment, Tables 1 to 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 45.7
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a laser printer, by Pentax: a curved mirror that gives nearly all the power
along the scan line, and a long plastic lens near the drum that mostly works across it. The mirror
sends the light back above the turning mirror (polygon), so the scanner is short. The table runs
from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius and r² = x² + y². y is along the scan line, x across it. The patent writes B
  with the two powers the other way round.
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
| 2 | even asphere | -260 | 0 | mirror |  |
| 3 | coordinate break |  | -77.8 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -5000 | -4 | 1.48617 |  |
| 6 | XY polynomial | -542 | 0 | air |  |
| 7 | coordinate break |  | -51.6 |  |  |
| 8 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 6 | 1.3E-07 | -5.5E-12 | 1.83E-16 |
| 5 | 0 | -6.14E-08 | -3.33E-12 | 1.35E-16 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^2 y^0 | 2.69E-02 |
| x^0 y^4 | 1.17E-07 |
| x^2 y^2 | -9E-07 |
| x^4 y^0 | -1E-05 |
| x^0 y^6 | -8.57E-12 |
| x^2 y^4 | 7.5E-11 |
| x^0 y^8 | 9.15E-17 |
| x^2 y^6 | -3E-15 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 4 | 0 | decenter first |
| 3 | 0 | 0 | 0 | 4 | 0 | decenter first |
| 4 | 2.1 | 0 | 0 | 0 | 0 | decenter first |
| 7 | -2.1 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 51.6 | mm | 1 | printed | Table 1, text.md |
| tilt | distance from the last surface to the drum, taken as the paraxial image of the turning mirror across the scan line |  | 51.6 | mm | 1 | printed | Table 1, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The angle between the light that falls on the curved mirror and the light that leaves it is not in
  the text. 8 degrees is chosen here; angles from 0 to 8 degrees give the same focus to 0.4 mm.
- The scan constant is printed 135.5: the spot moves by 135.5 mm for each radian of the scan angle.
- The lens is moved by 2.1 mm across the scan line towards the turning mirror, as printed.
- Traced through the whole system up to 45.7 degrees on both sides (spot at 108.3 mm): along the
  scan line the focus stays within 0.7 mm of the drum. Across it the focus lies between -0.1 and
  +0.1 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.38 and 0.52. The scan line is straight to
  0.07 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
