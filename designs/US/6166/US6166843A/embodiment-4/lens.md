# US6166843A, fourth embodiment: laser scanner with one element that is lens and mirror

- lens: US6166843A/embodiment-4
- source: US6166843A
- example: Fourth embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid, mirror, tilted and decentered
- materials: plastic
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

The scanning optics of a laser printer with only one element behind the turning mirror. The light
enters the plastic element through its front, is reflected at its back and leaves through the
front again. Both faces are free-form surfaces. The element focuses the laser on the drum and
makes the spot move evenly. A lens in front of the turning mirror focuses the beam on this mirror
in one direction, so that small wobbles of the mirror do not matter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives distances along the middle ray, tilts and decenterings. The places here were
  calculated from them. y is along the scan line and x across it.
- The refractive index is at 780 nm.
- Toroid: the first radius is in the YZ plane, along the scan line, the second in the XZ plane. Along the scan line the
  profile is z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + A2 y² + A4 y⁴ + … + A12 y¹², with c = 1/radius.
- Across the scan line surfaces with a line in the table "Curvature across the scan line" are circles whose curvature
  changes with y: 1/r(y) = 1/r + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸, with r the printed radius at y = 0.

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 55.424 | 2 | 1.48617 / 57.4 | lens in front of the turning mirror, surface 1 in the patent |
| 2 | sphere | infinity | 113 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 49.8782025 | mirror | stop, turning mirror (polygon), surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | toroid | y: -252.156, x: -5529.597 | 5 | 1.48617 / 57.4 | front of the scanning element, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | toroid | y: -266.02, x: -114.19 | -5 | mirror | back of the scanning element, a mirror, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | toroid | y: -252.156, x: -5529.597 | -131.9214338 | air | front of the scanning element, second pass, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 0.00273084 | 1.76006E-09 | -7.69198E-11 | 1.21746E-15 | 1.19431E-18 | 6.37625E-23 |
| 8 | 0 | 8.71462E-04 | 3.44863E-08 | -2.52132E-11 | -8.42513E-16 | 9.53281E-20 | 1.12246E-22 |
| 10 | 0 | 0.00273084 | 1.76006E-09 | -7.69198E-11 | 1.21746E-15 | 1.19431E-18 | 6.37625E-23 |

Curvature across the scan line:

| surface | D2 | D4 | D6 | D8 |
|---|---|---|---|---|
| 6 | 1.05152E-06 | -5.59027E-11 | -1.90473E-14 | -3.38685E-18 |
| 8 | 8.33356E-07 | 2.20100E-11 | -4.32275E-14 | 4.50414E-18 |
| 10 | 1.05152E-06 | -5.59027E-11 | -1.90473E-14 | -3.38685E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -180 | 4 | -180 | decenter first |
| 5 | -3.4878237 | 0 | 0 | -11 | 0 | decenter first |
| 7 | -4 | 0 | 0 | 0 | 0 | decenter first |
| 9 | 4 | 0 | 0 | 0 | 0 | decenter first |
| 11 | 1.4009248 | 0 | -180 | 0.4222663 | -180 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| a2 | angle between the light that enters the scanning element and the light that leaves it | middle of the scan | 7.42 | deg | 0.03 | printed | table of the embodiment, alpha 2 |
| d6_y | distance of the focus along the scan line from the front of the element | middle of the scan | 131.925 | mm | 1.5 | printed | table of the embodiment, d6 |
| d6_x | distance of the focus across the scan line from the front of the element | middle of the scan | 131.925 | mm | 1.5 | printed | table of the embodiment, d6 |

## Printed but not compared

- Evenness of the scan, field curvature and bow: only as curves in figures.

## Notes

- The turning mirror is in its middle position here. Turned by 10 degrees about the axis across
  the scan line it moves the spot by 47.2 mm, by 16 degrees 75.6 mm: 2.362 and 2.362 mm per degree
  of the beam, so the scan is even, as wanted.
- In the middle of the scan the light comes to a focus 132.5 mm behind the element along the scan
  line and 131.8 mm across it; the patent prints 131.925 mm to the drum.
- The decentering of the front is measured at right angles to the light, so on the tilted surface
  it is longer by 1 / cos of the tilt. This and the signs of the tilts were settled by the printed
  angle between the light that enters the element and the light that leaves it.
- The Abbe number of the plastic is not printed. 57.4 is the one of acrylic, which has this index
  at 780 nm.
- Misprint: the exponent of the term of the 8th power of the back (AM8) is printed as 10^-1.
  10^-16 is used, as in the other tables of the patent; with it the scan line is even and sharp
  over 44 degrees to each side.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
