# Laser scanner for four drums, inner beam, 200 mm

- lens: US6717705B2/embodiment-2-inner-beam
- source: US6717705B2
- example: Second embodiment, inner beam, Tables 6 to 8 and 10, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid or cylinder, freeform XY polynomial, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- half_field_deg: 30.9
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
  The spot in the middle of the scan then lies 1.89 mm from the axis.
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
- Stop: 48.5 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 30.9 degrees.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -105 | 5 | 1.48617 | asphere |
| 2 | sphere | -100 | 2.5 | air |  |
| 3 | sphere | infinity | 11.5 | 1.48617 |  |
| 4 | toroid | y: -100, x: -100 | 102.5 | air | asphere |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -648.4 | 5 | 1.48617 |  |
| 7 | sphere | -1800 | 0 | air |  |
| 8 | coordinate break |  | 92.07 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 1 | 0 | 0 | 1.16E-06 | -1.25E-10 |
| 4 | 0 | -6.13E-06 | 8.71E-07 | -4.72E-11 |

Change of the curvature across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| 4 | 4.64E-06 | 2.94E-06 | 6.85E-09 | -1.32E-09 | -3.56E-12 | -3.34E-13 |

| term | surface 6 |
|---|---|
| K | 0 |
| x^1 y^0 | 3.94E-02 |
| x^0 y^2 | 1.912E-06 |
| x^2 y^0 | 1.651E-02 |
| x^1 y^2 | -5.986E-07 |
| x^3 y^0 | -1.372E-05 |
| x^0 y^4 | 1.116E-07 |
| x^2 y^2 | -2.982E-07 |
| x^4 y^0 | -1.282E-07 |
| x^1 y^4 | -7.569E-11 |
| x^3 y^2 | 2.226E-09 |
| x^0 y^6 | -6.244E-12 |
| x^2 y^4 | -1.707E-11 |
| x^4 y^2 | -1.987E-11 |
| x^1 y^6 | 6.436E-15 |
| x^3 y^4 | -1.593E-13 |
| x^0 y^8 | 2.158E-16 |
| x^2 y^6 | 2.136E-15 |
| x^4 y^4 | -8.401E-15 |
| x^3 y^6 | -5.594E-17 |
| x^4 y^6 | -1.385E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 2.5 | 0 | 0 | 0 | 0 | decenter first |
| 8 | -2.5 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 200 | mm | 0.8 | printed | data of Second embodiment, inner beam, Tables 6 to 8 and 10, in text.md |
| tilt | distance from the last surface to the drum, taken as the paraxial image of the turning mirror across the scan line |  | 92.07 | mm | 1.5 | printed | Table 6, text.md |
| spot_x | place of the spot on the drum across the scan line (x) | middle of the scan, beam tilted by 0.92 degrees across the scan line | 1.89 | mm | 0.05 | printed | Table 6, text.md, DECZ of the drum |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The lens near the drum is moved by 2.5 mm across the scan line (DECZ).
- In front of the turning mirror stands a cylinder lens that is not in the table: radius 51.08 mm
  across the scan line (printed with a minus sign), 4.00 mm thick, index 1.51072, 97.00 mm from the
  mirror.
- The radius of surface 1 is printed -100.00. It is -105.00: only then the focal length is 200.0 mm
  and the focus along the scan line lies on the drum to 0.5 mm up to 20 degrees; with -100.00 it
  lies 9.6 mm behind it.
- The term B42 (x^2 y^4 here) is printed 1.707 x 10^-11 without a minus sign. The other tables of
  the first and second embodiments have a minus sign there, and with it the focus across the scan
  line stays within 2.2 mm of the drum; as printed it is off by 11 mm at the ends.
- Traced through the whole system up to 30.9 degrees on both sides (spot at 107.8 mm): along the
  scan line the focus stays within 0.3 mm of the drum. Across it the focus lies between -2.2 and
  -0.1 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 0.69 and 0.73. The scan line is straight to
  0.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
