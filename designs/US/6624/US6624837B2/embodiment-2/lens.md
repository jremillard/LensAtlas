# Laser scanner with one element that is lens and mirror, 135.5 mm

- lens: US6624837B2/embodiment-2
- source: US6624837B2
- example: Second embodiment, Tables 4 to 6, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 45.7
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a laser printer with only one plastic element behind the turning mirror, by
Pentax. The light goes in through the front, is reflected at the back and comes out through the
front again. The back is a free-form surface, tilted against the front, which sends the light away
above the turning mirror and keeps the scan line straight. The table runs from the turning mirror to
the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The object distance is for the direction along the scan line. Across it the light comes from a
  line focus on the turning mirror, at the stop.
- The axes do not turn round at the mirror. Behind it the light runs against z and thicknesses are
  negative; the radii keep the signs of the patent. Surfaces 1 and 3 are the same face, passed
  twice.
- The curvature across the scan line changes along it: 1/r(Y) = 1/r + B1 Y + B2 Y² + …, with r the
  radius in the radius cell. It is measured in the plane parallel to the axis.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius and r² = x² + y². y is along the scan line, x across it. The patent writes B
  with the two powers the other way round.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about y. A positive tilt about y turns the z axis towards +x. Its thickness follows the new z
  axis.

## System

- Object at a distance of 312.4 from surface 1.
- Stop: 50 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.7 degrees.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | toroid | y: -265.955, x: -4040 | 5 | 1.51921 |  |
| 3 | XY polynomial | -232.809 | -5 | mirror |  |
| 4 | toroid | y: -265.955, x: -4040 | 0 | air |  |
| 5 | coordinate break |  | -160.066 |  |  |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 9.08569E-04 | -5.03458E-11 | -3.68155E-11 | 2.79607E-17 | 8.32533E-21 | 5.65624E-25 |
| 4 | 0 | 9.08569E-04 | -5.03458E-11 | -3.68155E-11 | 2.79607E-17 | 8.32533E-21 | 5.65624E-25 |

Change of the curvature across the scan line:

| surface | B2 | B4 | B6 | B8 |
|---|---|---|---|---|
| 2 | 2.71931E-08 | -1.10719E-11 | -8.1516E-15 | 9.91991E-17 |
| 4 | 2.71931E-08 | -1.10719E-11 | -8.1516E-15 | 9.91991E-17 |

| term | surface 3 |
|---|---|
| K | 0 |
| x^1 y^0 | -4.5984E-02 |
| x^0 y^2 | 2.9166E-04 |
| x^2 y^0 | -1.9431E-03 |
| x^1 y^2 | 3.2451E-06 |
| x^3 y^0 | -1.9645E-06 |
| x^0 y^4 | 3.8681E-08 |
| x^2 y^2 | 2.0453E-07 |
| x^4 y^0 | 1.4789E-06 |
| x^1 y^4 | 1.7809E-10 |
| x^3 y^2 | -2.3905E-09 |
| x^0 y^6 | -1.6352E-11 |
| x^2 y^4 | -2.6493E-11 |
| x^4 y^2 | 1.1671E-11 |
| x^1 y^6 | -4.4024E-13 |
| x^3 y^4 | 8.0116E-13 |
| x^0 y^8 | 1.1046E-15 |
| x^2 y^6 | 2.2159E-14 |
| x^4 y^4 | -1.4362E-13 |
| x^1 y^8 | 1.802E-16 |
| x^3 y^6 | -7.4881E-16 |
| x^0 y^10 | -5.6577E-19 |
| x^2 y^8 | 1.2789E-18 |
| x^4 y^6 | -4.3789E-17 |
| x^1 y^10 | -2.971E-20 |
| x^3 y^8 | 3.9773E-19 |
| x^0 y^12 | 8.0406E-23 |
| x^2 y^10 | 3.4579E-21 |
| x^4 y^8 | 1.6323E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | -8.4009 | 0 | decenter first |
| 5 | 0.46374 | 0 | 0 | 0.2959 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the front of the element to the drum, taken as the focus along the scan line | middle of the scan | 160.066 | mm | 1 | printed | Table 4, text.md |
| a2 | angle between the light that enters the element and the light that leaves it | middle of the scan | 8.1 | deg | 0.05 | printed | Table 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The tilt of the element is not in the text. Two tilts give the printed angle of 8.1 degrees
  between the light that goes in and comes out: 0 and -8.40 degrees. With the second the scan line
  is straight to 0.4 mm, with the first it is bent by 4 mm, so the second is right.
- In front of the turning mirror stands a lens that is not in the table: radii -72.000 along the
  scan line and 55.424 across it, 2.000 mm thick, index 1.48617, 113.0 mm from the mirror. Along the
  scan line it spreads the light: seen from the element the light comes from a point 312.4 mm in
  front of surface 1 (calculated from these numbers). Across it, it makes the line focus on the
  turning mirror.
- The scan constant is printed 135.5: the spot moves by 135.5 mm for each radian of the scan angle.
- The table calls the first aspheric term AN2 in the first embodiment; AM2 is meant.
- Traced through the whole system up to 45.7 degrees on both sides (spot at 107.6 mm): along the
  scan line the focus stays within 0.8 mm of the drum. Across it the focus lies between -7.4 and
  +3.1 mm from the drum if the line focus stands exactly on the turning point of the light, and the
  magnification from the mirror to the drum is between 2.17 and 3.11. The scan line is straight to
  0.35 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
