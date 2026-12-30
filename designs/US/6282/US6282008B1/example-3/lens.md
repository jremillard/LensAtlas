# Laser scanner with two freeform prisms, 0.1 NA

- lens: US6282008B1/example-3
- source: US6282008B1
- example: Example 3, in text.md
- type: laser scanning lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A scanner that draws a line with a light point. The light of a laser diode goes through small
plastic prisms with free curved faces and a moving mirror between them to a surface 104 mm or more
away. By Olympus, from the patent "Scanning optical system".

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
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 75.72 | 0.69 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -1.0746199 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.4617738 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.10935 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -0.9562666 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 1.0646747 | 1.5254 / 55.8 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -2.6348693 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.4983561 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 104 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.24198 | 0.011028 | -0.24198 | 0.024381 | 0.029358 | 0.024381 |
| x^0 y^2 | -0.0070455 | 0.047748 | -0.0070455 | -0.0037603 | 0.011433 | -0.0037603 |
| x^2 y^1 | 0.050522 | 0.013967 | 0.050522 | 0.0020867 | 0.0042206 | 0.0020867 |
| x^0 y^3 | 8.704700E-04 | -0.0024794 | 8.704700E-04 | 3.024900E-04 |  | 3.024900E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 68.84 | 0 | 0 | decenter first |
| 4 | 0 | 2.7642887 | 34.86 | 0 | 0 | decenter first |
| 6 | 0 | -1.6540163 | -34.86 | 0 | 0 | decenter first |
| 8 | 0 | 2.6792243 | 21.16 | -15 | 0 | decenter first |
| 10 | -0.2562309 | 3.57 | -160.0822324 | -14.1397954 | 5.0584623 | decenter first |
| 12 | 0 | 3.0425266 | -35.54 | 0 | 0 | decenter first |
| 14 | 0 | -1.8568693 | 35.54 | 0 | 0 | decenter first |
| 16 | 0 | -1.3936073 | 70.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| line_y | place where the ray straight ahead meets the scanned plane, y, with the mirror turned by 15 degrees | (0, 0) | 0 | mm | 0.53 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam with the printed numerical aperture of 0.1 was traced from the light source to the
  scanned plane. It meets there within 0.064 mm (rms diameter).
- The table marks the mirror as the stop and as "DM", deflecting mirror, so its row is a mirror
  here.
- The table has the mirror turned by 15 degrees, the end of its range of plus and minus 15
  degrees. The light point is then 63.47 mm beside the middle. With 7.5 degrees it is traced at
  29.58 mm and with 0 degrees in the middle, so the line is drawn evenly. The path stays straight
  within 0.15 mm in y.
- For the middle position of the mirror, set the tilt of the mirror about y to 0 in the patent's
  table.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
