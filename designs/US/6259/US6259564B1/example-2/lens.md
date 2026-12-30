# Camera viewfinder with a freeform prism, 0.4x

- lens: US6259564B1/example-2
- source: US6259564B1
- example: Example 2, in text.md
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

The viewfinder of a camera. A block of plastic with three curved faces that are used five times
forms a small picture: the light goes in through the first face, is reflected three times inside,
once by the first face, and leaves through the first face. A second block with two flat mirrors
and a lens show the picture to the eye, upright. The curved faces of the blocks are tilted and
have no axis of symmetry, only a plane. By Olympus, from the patent "Finder optical system".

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
- Entrance pupil diameter 1.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 22.59), (0, -22.59), (16.05, 0), (16.05,
  22.59), (16.05, -22.59).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.89 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.9301913 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -3.8346728 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.0939473 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -5.3973544 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -1.8170349 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -0.5 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -23.2 | -7.8599981 | 1.5254 / 56.2 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 11.8279328 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 4.3803439 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.9999933 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | even asphere | 13.51 | 3 | 1.4924 / 57.6 | surface 12 in the patent |
| 24 | sphere | -52.38 | 15 | air | surface 13 in the patent |
| 25 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 0 | -9.196200E-05 | 3.388800E-07 | -4.896300E-09 |

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.031022 | -0.027184 | -0.031022 | -0.026416 | -0.031022 |
| x^0 y^2 | -0.0078783 | -0.019035 | -0.0078783 | -0.013943 | -0.0078783 |
| x^2 y^1 | -0.0023226 | -9.860000E-04 | -0.0023226 | -8.112800E-04 | -0.0023226 |
| x^0 y^3 | 3.223700E-04 | 3.047100E-04 | 3.223700E-04 | -2.478300E-04 | 3.223700E-04 |
| x^4 y^0 | -3.384900E-04 | -1.729400E-04 | -3.384900E-04 | -8.800300E-05 | -3.384900E-04 |
| x^2 y^2 | 2.568800E-04 | 2.380400E-04 | 2.568800E-04 | -5.378700E-05 | 2.568800E-04 |
| x^0 y^4 | -4.504500E-05 | -1.033400E-04 | -4.504500E-05 | -5.813800E-05 | -4.504500E-05 |
| x^4 y^1 | -1.153600E-05 | 2.189300E-05 | -1.153600E-05 | -6.891500E-06 | -1.153600E-05 |
| x^2 y^3 | -1.832000E-05 | -2.354100E-05 | -1.832000E-05 | -7.937500E-06 | -1.832000E-05 |
| x^0 y^5 | 7.821400E-07 | 1.293300E-05 | 7.821400E-07 | -3.766800E-06 | 7.821400E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.31 | -1.09 | 0 | 0 | decenter first |
| 4 | 0 | -2.6462197 | 28.31 | 0 | 0 | decenter first |
| 6 | 0 | 0.9400981 | -28.31 | 0 | 0 | decenter first |
| 8 | 0 | 7.0214375 | -30.84 | 0 | 0 | decenter first |
| 10 | 0 | -4.9551756 | 30.84 | 0 | 0 | decenter first |
| 12 | 0 | 5.955643 | 1.09 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -0.04 | 0 | 0 | decenter first |
| 16 | 0 | 0.0054873 | -42.63 | 0 | 0 | decenter first |
| 18 | 0 | 10.8984864 | 89.97 | 0 | 0 | decenter first |
| 20 | 0 | 4.761679 | -47.51 | 0 | 0 | decenter first |
| 22 | 0 | -0.0036652 | 0.21 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x | magnification, tangent of the angle behind divided by the tangent in front | (16.05, 0), x direction | 0.4 |  | 0.0052 | printed | text, data of the example |
| m_y | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | (0, 22.59) and (0, -22.59), y direction | 0.4 |  | 0.006 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the table lists a coefficient C_5 of the first free-form surface and no C_6. C_5 would
  make the block unsymmetrical, so the number is read as C_6.
- Misprint: the tilt of place (7) is printed as 47.30 degrees. With it the light leaves the block
  at a slant and the picture is not sharp. With -47.30 the middle ray meets every printed point,
  the light leaves parallel and the magnification is as printed.
- The light leaves slightly divergent, as from a picture 2 m away. For its calculation the patent
  puts an ideal lens of 10 mm focal length into the pupil of the eye and an image 10.05 mm behind
  it. Both are left out here.
- Traced: magnification 0.404 in x and 0.404 in y. The light of each point leaves within 0.02 to
  0.09 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
