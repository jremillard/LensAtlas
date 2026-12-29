# Projection lens with freeform prisms, 24.13 mm

- lens: US6798583B1/example-4
- source: US6798583B1
- example: Example 4, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.13
- half_field_deg: 20.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small projection lens for a mirror chip or a reflecting liquid crystal chip. The light is folded
in plastic or glass prisms with free curved faces. The table runs backwards, from the screen to
the chip. By Olympus, from the patent "Projection optical apparatus".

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

- Object at a distance of 1200 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 7.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.851), (0, -12.851), (16.918, 0), (16.918,
  12.851), (16.918, -12.851), (-16.918, 0), (-16.918, 12.851), (-16.918, -12.851).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 13.77 | 1.7552 / 27.6 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -10.3591143 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -3.06 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | -1 | air | stop, surface 4 in the patent |
| 8 | XY polynomial | infinity | -22.78 | 1.5088 / 68.2 | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 17.0257242 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -20.0362927 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -1.1667262 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0042989 | -5.974900E-04 | -0.0022464 | 7.714600E-04 | 0.0053916 | -0.0048608 | 4.669900E-04 |
| x^1 y^1 | -0.0012883 | -0.0011772 | -8.784000E-04 | -0.033221 | -8.516400E-04 | 5.508900E-04 | 0.01573 |
| x^0 y^2 | 0.010182 | 0.0019769 | -0.012195 | -0.0046107 | 0.0048949 | -0.0032594 | 0.0032156 |
| x^3 y^0 | 2.615500E-06 | -1.122300E-06 | -2.771800E-04 | -2.398000E-04 | 6.165600E-06 | 6.815200E-06 | -1.535400E-05 |
| x^2 y^1 | 5.916700E-05 | -3.871800E-06 | -5.235200E-04 | 0.0012005 | 3.839500E-05 | -3.111100E-05 | -3.290000E-04 |
| x^1 y^2 | 1.070900E-05 | -2.349400E-05 | -3.732200E-05 | -1.951300E-04 | -3.899800E-05 | -3.503200E-05 | -0.001315 |
| x^0 y^3 | -6.810500E-05 | 2.972800E-05 | 4.892900E-04 | 7.390600E-05 | 1.384600E-08 | -3.460000E-05 | 4.366500E-05 |
| x^4 y^0 |  | -5.488500E-07 |  |  | 6.976900E-07 | 3.236500E-07 |  |
| x^3 y^1 |  | -5.820000E-07 |  |  | 8.910900E-07 | 3.212800E-06 |  |
| x^2 y^2 |  | 5.284100E-07 |  |  | -3.250700E-08 | -3.445100E-06 |  |
| x^1 y^3 |  | -2.097500E-07 |  |  | -3.044700E-08 | 2.733300E-06 |  |
| x^0 y^4 |  | 2.214700E-07 |  |  | 7.426300E-07 | 5.683000E-07 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 10.3591143 | 45 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 0 | 0 | 45 | decenter first |
| 9 | 0 | 0 | 22.5036677 | -0.0031943 | -0.002843 | decenter first |
| 11 | -0.0057719 | -7.052523 | 44.9973651 | 0.0044402 | -0.0004891 | decenter first |
| 13 | 0.007096 | 8.298881 | 22.4989671 | -0.000066 | 0.000288 | decenter first |
| 15 | -0.0070711 | 0 | 0 | 0 | -45 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.168 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.13 mm was traced with a ray close to
  the axial ray (in y it is 23.73 mm).
- A face that is used more than once has a row for each pass.
- Fields: from the size of the screen, 730.0 mm x 547.5 mm at 1,200 mm. The chip is 13.61 mm x
  10.21 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
