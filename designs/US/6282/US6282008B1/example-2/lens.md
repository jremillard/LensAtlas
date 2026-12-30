# Laser scanner with two freeform prisms, 0.1 NA

- lens: US6282008B1/example-2
- source: US6282008B1
- example: Example 2, in text.md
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
- Stop: surface 7.
- Numerical aperture at the object 0.1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 2.35 | 2.3 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -0.6210354 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.0557726 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0.9369481 | mirror | stop, scanning mirror, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.049611 | 1.5254 / 55.8 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -0.4131601 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 60.37 | 107.8 | air | surface 7 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.21996 | -0.4523 | -0.10053 | -0.037869 |
| x^0 y^2 | -0.064635 | -0.37634 | -0.10318 | -0.0031252 |
| x^2 y^1 | -8.760400E-04 | -0.04104 | 0.017444 | -0.0021026 |
| x^0 y^3 | 2.536400E-04 | -0.038502 | 0.0064528 | -0.0013598 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -57.74 | 0 | 0 | decenter first |
| 4 | 0 | -0.9832676 | -43.93 | 0 | 0 | decenter first |
| 6 | 0 | -0.4150231 | 11.67 | -15 | 0 | decenter first |
| 8 | 0.2510545 | -0.63 | 3.0331695 | 14.9799313 | -0.7846999 | decenter first |
| 10 | 0 | -0.3568147 | -36.87 | 0 | 0 | decenter first |
| 12 | 0 | -0.6139208 | 123.94 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| line_y | place where the ray straight ahead meets the scanned plane, y, with the mirror turned by 15 degrees | (0, 0) | 0 | mm | 0.05 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam with the printed numerical aperture of 0.1 was traced from the light source to the
  scanned plane. It meets there within 0.028 mm (rms diameter).
- The table marks the mirror as the stop and as "DM", deflecting mirror, so its row is a mirror
  here.
- The table has the mirror turned by 15 degrees, the end of its range of plus and minus 15
  degrees. The light point is then 45.46 mm beside the middle. With 7.5 degrees it is traced at
  22.01 mm and with 0 degrees in the middle, so the line is drawn evenly. The path stays straight
  within 0.15 mm in y.
- For the middle position of the mirror, set the tilt of the mirror about y to 0 in the patent's
  table.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
