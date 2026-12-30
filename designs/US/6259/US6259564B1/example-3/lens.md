# Camera viewfinder with a freeform prism, 0.4x

- lens: US6259564B1/example-3
- source: US6259564B1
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

The viewfinder of a camera. A block of plastic with a round entrance face, two curved mirrors
inside and a curved exit face forms a small picture. A second block with a flat roof mirror and a
lens show the picture to the eye. The roof, which turns left and right, is drawn as one flat
mirror here. The curved faces of the blocks are tilted and have no axis of symmetry, only a plane.
By Olympus, from the patent "Finder optical system".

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
| 1 | sphere | infinity | 0.92 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -10.21 | 12.0494814 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -7.5173325 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 9.0557466 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.9945004 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | air | surface 6 in the patent |
| 12 | sphere | 17.52 | 21.64 | 1.5254 / 56.2 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 5.8124177 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 1.2 | air | surface 9 in the patent |
| 17 | even asphere | 29.02 | 3 | 1.4924 / 57.6 | surface 10 in the patent |
| 18 | sphere | -17.59 | 15 | air | surface 11 in the patent |
| 19 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -7.013200E-05 | -5.729800E-07 | 2.089300E-08 |

| term | surface 5 | surface 7 | surface 9 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.014104 | 0.009662 | 0.045031 |
| x^0 y^2 | -0.013604 | 0.0063102 | 0.036824 |
| x^2 y^1 | -5.492400E-05 | 1.240000E-04 |  |
| x^0 y^3 | -4.158000E-05 | 1.027000E-04 |  |
| x^4 y^0 | -3.208400E-05 | -3.278000E-05 |  |
| x^2 y^2 | -4.305900E-05 | -4.714000E-05 |  |
| x^0 y^4 | -3.267000E-05 | -2.927100E-05 |  |
| x^4 y^1 | 2.308400E-08 | 2.484900E-06 |  |
| x^2 y^3 | -5.003700E-07 | 1.201500E-06 |  |
| x^0 y^5 | 1.117600E-08 | 1.492200E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -0.96 | 0 | 0 | decenter first |
| 4 | 0 | -0.1319001 | -17.03 | 0 | 0 | decenter first |
| 6 | 0 | -2.3953731 | -44.1 | 0 | 0 | decenter first |
| 8 | 0 | 4.502572 | -23.66 | 0 | 0 | decenter first |
| 10 | 0 | 0.148217 | -4.25 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 135 | 0 | 0 | decenter first |
| 15 | 0 | 5.8124177 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x | magnification, tangent of the angle behind divided by the tangent in front | (16.05, 0), x direction | 0.4 |  | 0.006 | printed | text, data of the example |
| m_y | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | (0, 22.59) and (0, -22.59), y direction | 0.4 |  | 0.0088 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprints: C_6 of the second free-form surface is printed as 6.3102 x 10^3 and its C_17 as
  2.4849 x 10^6. The minus signs of the powers of ten are lost. 6.3102E-03 and 2.4849E-06 give a
  sharp picture.
- The light leaves slightly divergent, as from a picture 2 m away. For its calculation the patent
  puts an ideal lens of 10 mm focal length into the pupil of the eye and an image 10.05 mm behind
  it. Both are left out here.
- Traced: magnification 0.404 in x and 0.406 in y. The light of each point leaves within 0.03 to
  0.16 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
