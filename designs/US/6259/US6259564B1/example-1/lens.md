# Camera viewfinder with a freeform prism, 0.4x

- lens: US6259564B1/example-1
- source: US6259564B1
- example: Example 1, in text.md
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
forms a small picture: the light goes in through the first face, is reflected three times inside
and leaves through the second one. A second block with two flat mirrors and a lens show the
picture to the eye, upright. The curved faces of the blocks are tilted and have no axis of
symmetry, only a plane. By Olympus, from the patent "Finder optical system".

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
| 1 | sphere | infinity | 1.9 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.749432 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.3117402 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -5.9847361 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.749432 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 1.4235946 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.5080272 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 21.82 | 7.6501619 | 1.5254 / 56.2 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | -8.5984446 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 12.7608696 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 1.0013 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | even asphere | 13.59 | 3 | 1.4924 / 57.6 | surface 12 in the patent |
| 24 | sphere | -52.69 | 15 | air | surface 13 in the patent |
| 25 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 0 | -5.193400E-05 | -2.101200E-06 | 4.311600E-08 |

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0011739 | -0.005805 | -0.01622 | 0.0011739 | -0.005805 |
| x^0 y^2 | 0.0030375 | -0.0025703 | -0.01167 | 0.0030375 | -0.0025703 |
| x^2 y^1 | 2.355700E-04 | -1.345400E-04 | 3.294900E-04 | 2.355700E-04 | -1.345400E-04 |
| x^0 y^3 | 3.825100E-05 | -2.237200E-05 | 1.660800E-04 | 3.825100E-05 | -2.237200E-05 |
| x^4 y^0 | 3.039000E-05 | 2.737400E-04 | -4.039700E-05 | 3.039000E-05 | 2.737400E-04 |
| x^2 y^2 | -6.570800E-05 | 8.530000E-06 | -7.314900E-05 | -6.570800E-05 | 8.530000E-06 |
| x^0 y^4 | -3.285200E-05 | 1.891100E-05 | -3.050500E-05 | -3.285200E-05 | 1.891100E-05 |
| x^4 y^1 | 2.712700E-06 | -7.523600E-06 | -1.152400E-06 | 2.712700E-06 | -7.523600E-06 |
| x^2 y^3 | 2.008000E-06 | -3.232900E-06 | -8.581200E-07 | 2.008000E-06 | -3.232900E-06 |
| x^0 y^5 | 3.608400E-06 | 3.784000E-06 | 1.188800E-05 | 3.608400E-06 | 3.784000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.79 | -13.94 | 0 | 0 | decenter first |
| 4 | 0 | 3.4389277 | -47.21 | 0 | 0 | decenter first |
| 6 | 0 | -6.5767618 | 106.29 | 0 | 0 | decenter first |
| 8 | 0 | -1.8318934 | -59.08 | 0 | 0 | decenter first |
| 10 | 0 | 3.4389277 | -47.21 | 0 | 0 | decenter first |
| 12 | 0 | -0.9054714 | 7.67 | 0 | 0 | decenter first |
| 14 | 0 | 0.0028976 | -0.06 | 0 | 0 | decenter first |
| 16 | 0 | -0.0047294 | 52.82 | 0 | 0 | decenter first |
| 18 | 0 | 11.3189421 | 26.64 | 0 | 0 | decenter first |
| 20 | 0 | -6.2619411 | -26.64 | 0 | 0 | decenter first |
| 22 | 0 | 11.238305 | 0.74 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x | magnification, tangent of the angle behind divided by the tangent in front | (16.05, 0), x direction | 0.4 |  | 0.0055 | printed | text, data of the example |
| m_y | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | (0, 22.59) and (0, -22.59), y direction | 0.4 |  | 0.006 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The light leaves slightly divergent, as from a picture 2 m away. For its calculation the patent
  puts an ideal lens of 10 mm focal length into the pupil of the eye and an image 10.05 mm behind
  it. Both are left out here.
- Traced: magnification 0.404 in x and 0.404 in y. The light of each point leaves within 0.02 to
  0.07 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
