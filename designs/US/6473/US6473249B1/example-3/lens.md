# Camera viewfinder with a freeform prism and a pentaprism, 0.34x

- lens: US6473249B1/example-3
- source: US6473249B1
- example: Example 3, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 26.8
- wavelength_um: 0.58756
- reading: AI

## Description

The viewfinder of a camera. A block of plastic with five curved faces, three of them mirrors
inside, forms a small picture. A pentaprism and a lens behind it show it to the eye, upright. The
faces of the first block are tilted and have no axis of symmetry, only a plane. By Olympus, from
the patent "Prism optical system and image pickup apparatus using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.59), (0, -22.59), (16.05, 0), (16.05,
  22.59), (16.05, -22.59).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.94 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.6591181 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.0293657 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -6.6246034 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.3748425 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 1.0106082 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 1 | air | surface 7 in the patent |
| 14 | sphere | 20.59 | 13.8 | 1.5254 / 56.2 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | -10.4334067 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 10.2314367 | mirror | mirror inside the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | -184.32 | 1 | air | surface 11 in the patent |
| 21 | even asphere | 28.46 | 3 | 1.4924 / 57.6 | surface 12 in the patent |
| 22 | sphere | -26.75 | 15 | air | surface 13 in the patent |
| 23 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | 0 | -3.243400E-05 | -1.222700E-06 | 5.021400E-08 |

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.055207 | -0.013221 | -0.022429 | -0.011252 | -0.048688 |
| x^0 y^2 | -0.013221 | -0.0018121 | -0.013074 | -7.923600E-04 | -0.026178 |
| x^2 y^1 |  | 0.0011703 | 2.050100E-04 | -3.220700E-04 | -0.0015175 |
| x^0 y^3 |  | 1.519200E-04 | -2.825600E-05 | -3.832100E-04 | -0.0014982 |
| x^4 y^0 |  | 1.019600E-04 | -1.651900E-05 | 7.090500E-05 | 1.708000E-04 |
| x^2 y^2 |  | -4.231600E-05 | -1.489300E-05 | 1.441300E-05 | 1.272800E-04 |
| x^0 y^4 |  |  | -1.036700E-06 | -4.801300E-07 | 1.913100E-06 |
| x^4 y^1 |  |  |  | -5.124600E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.01 | 2.57 | 0 | 0 | decenter first |
| 4 | 0 | 0.0793144 | 48.53 | 0 | 0 | decenter first |
| 6 | 0 | 4.8317711 | -94.04 | 0 | 0 | decenter first |
| 8 | 0 | 4.7712713 | -6.26 | 0 | 0 | decenter first |
| 10 | 0 | 2.9923466 | -44.16 | 0 | 0 | decenter first |
| 12 | 0 | -0.0192643 | 3.36 | 0 | 0 | decenter first |
| 15 | 0 | 0 | 19.14 | 0 | 0 | decenter first |
| 17 | 0 | 3.6191884 | 45 | 0 | 0 | decenter first |
| 19 | 0 | -4.9592947 | 25.86 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x | magnification, tangent of the angle behind divided by the tangent in front | (16.05, 0), x direction | 0.34 |  | 0.01 | printed | text, data of the example |
| m_y | magnification, tangent of the angle behind divided by the tangent in front | (0, 22.59), y direction | 0.34 |  | 0.01 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The light leaves slightly divergent, as from a picture 2 m away. For its calculation the patent
  puts an ideal lens of 10 mm focal length into the pupil of the eye and an image 10.05 mm behind
  it. Both are left out here.
- The patent prints a pupil of the eye of 4 mm. Seen from the front that is 1.4 mm (4 mm times the
  magnification).
- Traced: magnification 0.346 in x and 0.342 in y. The light of each point leaves within 0.04
  degrees.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
