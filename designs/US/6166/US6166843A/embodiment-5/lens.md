# US6166843A, fifth embodiment: laser scanner with one element that is lens and mirror

- lens: US6166843A/embodiment-5
- source: US6166843A
- example: Fifth embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid, freeform XY polynomial, mirror, tilted and decentered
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
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of y^m z^n as Bm,n, with y along the scan
  line and z across it; here y^m is along the scan line and x takes the place of z. Bm,n is added
  to a sphere with the printed radius.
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
| 1 | toroid | y: -54.731, x: 55.424 | 2 | 1.48617 / 57.4 | lens in front of the turning mirror, surface 1 in the patent |
| 2 | sphere | infinity | 113 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 49.8782025 | mirror | stop, turning mirror (polygon), surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -387.121 | 5 | 1.48617 / 57.4 | front of the scanning element, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | toroid | y: -247.597, x: -114.901 | -5 | mirror | back of the scanning element, a mirror, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | -387.121 | -164.0630528 | air | front of the scanning element, second pass, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 2.13467E-05 | 3.52190E-08 | -8.10277E-12 | 3.95297E-16 | -3.17849E-19 | 8.13935E-23 |

Curvature across the scan line:

| surface | D2 | D4 | D6 | D8 |
|---|---|---|---|---|
| 8 | 5.54000E-07 | 4.46124E-11 | -1.03512E-14 | 7.35969E-18 |

| term | surface 6 | surface 10 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 5.029500E-04 | 5.029500E-04 |
| x^0 y^2 | 7.531700E-05 | 7.531700E-05 |
| x^1 y^2 | -1.367700E-06 | -1.367700E-06 |
| x^2 y^2 | 4.868800E-07 | 4.868800E-07 |
| x^0 y^4 | 5.048600E-11 | 5.048600E-11 |
| x^1 y^4 | 1.369300E-09 | 1.369300E-09 |
| x^2 y^4 | 5.035000E-11 | 5.035000E-11 |
| x^0 y^6 | -1.763300E-11 | -1.763300E-11 |
| x^1 y^6 | -7.604600E-14 | -7.604600E-14 |
| x^2 y^6 | -1.331200E-14 | -1.331200E-14 |
| x^0 y^8 | -6.751800E-16 | -6.751800E-16 |
| x^1 y^8 | 5.164000E-17 | 5.164000E-17 |
| x^2 y^8 | 9.188300E-18 | 9.188300E-18 |
| x^0 y^10 | -2.906800E-21 | -2.906800E-21 |
| x^1 y^10 | 8.480900E-21 | 8.480900E-21 |
| x^2 y^10 | 2.153000E-24 | 2.153000E-24 |
| x^0 y^12 | -3.394900E-22 | -3.394900E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -180 | 4 | -180 | decenter first |
| 5 | -3.4878237 | 0 | 0 | -11 | 0 | decenter first |
| 7 | -4.36 | 0 | 0 | 0 | 0 | decenter first |
| 9 | 4.36 | 0 | 0 | 0 | 0 | decenter first |
| 11 | 0.2445191 | 0 | -180 | -0.0540025 | -180 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| a2 | angle between the light that enters the scanning element and the light that leaves it | middle of the scan | 6.95 | deg | 0.03 | printed | table of the embodiment, alpha 2 |
| d6_y | distance of the focus along the scan line from the front of the element | middle of the scan | 164.063 | mm | 1.5 | printed | table of the embodiment, d6 |
| d6_x | distance of the focus across the scan line from the front of the element | middle of the scan | 164.063 | mm | 1.5 | printed | table of the embodiment, d6 |

## Printed but not compared

- Evenness of the scan, field curvature and bow: only as curves in figures.

## Notes

- The turning mirror is in its middle position here. Turned by 10 degrees about the axis across
  the scan line it moves the spot by 47.2 mm, by 16 degrees 75.4 mm: 2.360 and 2.357 mm per degree
  of the beam, so the scan is even, as wanted.
- In the middle of the scan the light comes to a focus 164.4 mm behind the element along the scan
  line and 164.0 mm across it; the patent prints 164.063 mm to the drum.
- The decentering of the front is measured at right angles to the light, so on the tilted surface
  it is longer by 1 / cos of the tilt. This and the signs of the tilts were settled by the printed
  angle between the light that enters the element and the light that leaves it.
- The Abbe number of the plastic is not printed. 57.4 is the one of acrylic, which has this index
  at 780 nm.
- For the outermost part of the scan (more than 33 degrees) the traced focus along the scan line
  moves away. Perhaps one of the high terms has a misprint; nothing was changed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
