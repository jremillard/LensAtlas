# Laser scanner for four drums, inner beam

- lens: US6717705B2/embodiment-3-inner-beam
- source: US6717705B2
- example: Third embodiment, inner beam, Tables 11, 12 and 14, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder, freeform XY polynomial, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a color laser printer with four drums, by Pentax. One turning mirror and one
f-theta lens serve the beams of all four colors, which go through it at different angles; each beam
has a long plastic lens of its own near its drum. This is the path of the inner beam. The free-form
face of the last lens keeps the scan line straight although the beam goes through the lenses at a
slant. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The beam leaves the turning mirror with a tilt of 0.92 degrees across the scan line, towards +x.
  The spot in the middle of the scan then lies 3.5 mm from the axis.
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + …, with r the
  radius in the radius cell. It is measured in the plane parallel to the axis.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius and r² = x² + y². y is along the scan line, x across it. The patent writes B
  with the two powers the other way round.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about y. A positive tilt about y turns the z axis towards +x. Its thickness follows the new z
  axis.

## System

- Object at infinity.
- Stop: 47.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -175 | 9 | 1.48617 |  |
| 2 | toroid | y: -65, x: -100 | 132.5 | air | asphere |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | -427 | 5 | 1.48617 |  |
| 5 | sphere | -1200 | 0 | air |  |
| 6 | coordinate break |  | 79.73 |  |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 2 | 0 | -8.21E-06 | 1.56E-07 | 1.05E-11 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| 2 | 8.62E-06 | 3.49E-06 | 2.21E-08 | -2.9E-09 | -1.82E-11 | 5.76E-13 |

| term | surface 4 |
|---|---|
| K | 0 |
| x^1 y^0 | 1.619E-03 |
| x^0 y^2 | -1.279E-06 |
| x^2 y^0 | 1.846E-02 |
| x^1 y^2 | 6.042E-07 |
| x^3 y^0 | -1.607E-05 |
| x^0 y^4 | 9.463E-08 |
| x^2 y^2 | -3.26E-07 |
| x^4 y^0 | -1.622E-06 |
| x^1 y^4 | -7.814E-11 |
| x^3 y^2 | -1.056E-10 |
| x^0 y^6 | -2.912E-12 |
| x^2 y^4 | 8.576E-13 |
| x^4 y^2 | -6.6E-10 |
| x^1 y^6 | 2.457E-15 |
| x^3 y^4 | 1.797E-12 |
| x^0 y^8 | 5.821E-17 |
| x^2 y^6 | 7.123E-16 |
| x^4 y^4 | -2.971E-14 |
| x^3 y^6 | -3.658E-16 |
| x^4 y^6 | -1.239E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 2.5 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -2.5 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| tilt | distance from the last surface to the drum, taken as the paraxial image of the turning mirror across the scan line |  | 79.73 | mm | 1.5 | printed | Table 11, text.md |
| spot_x | place of the spot on the drum across the scan line (x) | middle of the scan, beam tilted by 0.92 degrees across the scan line | 3.5 | mm | 0.05 | printed | Table 11, text.md, DECZ of the drum |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The lens near the drum is moved by 2.5 mm across the scan line (DECZ).
- In front of the turning mirror stands a cylinder lens that is not in the table: radius 51.08 mm
  across the scan line (printed with a minus sign), 4.00 mm thick, index 1.51072, 97.00 mm from the
  mirror.
- The term B01 (x^1 y^0 here) is printed 1.619 x 10^-8. The power must be -3: then the spot lies
  3.50 mm from the axis, exactly as printed.
- The term B02 (x^2 y^0 here) is printed 1.486 x 10^-2. Two digits have changed places: with 1.846 x
  10^-2 the focus across the scan line lies on the drum to 0.2 mm in the middle, with 1.486 it lies
  34 mm behind it. The outer beam has 1.832 x 10^-2.
- The focal length is printed 200 mm, as in the other two embodiments. The table gives 219.7 mm.
  Everything else fits: the focus along and across the scan line and the places of both spots.
- Traced through the whole system up to 30.9 degrees on both sides (spot at 118.5 mm): along the
  scan line the focus stays within 0.3 mm of the drum. Across it the focus lies between -1.4 and
  -0.1 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.44 and 0.49. The scan line is straight to
  0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
