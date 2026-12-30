# Folding prism camera with two freeform mirrors

- lens: US6278553B1/example-5
- source: US6278553B1
- example: Fifth Embodiment, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens that is one block of glass, by Canon. Two curved mirrors inside the block fold the
light and form most of the picture. Parts of the block have an index that changes slightly from
place to place, to correct colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  In the patent C20 is x², C02 is y², C03 is y³, C21 is x²y and so on.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The patent gives the place of each surface (Yi, Zi) and its turn θi from the first surface. So
  each surface has a coordinate break to its place and one back. θi has the opposite sign here; only
  so the light passes the middle of the image.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.8), (0, -9.8), (7.4, 0), (7.4, 9.8), (7.4,
  -9.8).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.79 | air | stop, reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -35.541 | 0 | 1.524437 | prism, entrance face |
| 4 | coordinate break |  | 7.4 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 0 | 1.51633 / 64.15 |  |
| 7 | coordinate break |  | 8 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | mirror |
| 10 | coordinate break |  | -12.02 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | mirror |
| 13 | coordinate break |  | 0 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | 1.524437 |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | air | prism, exit face |
| 19 | coordinate break |  | 0 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 9 | surface 12 | surface 18 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -3.8191E-03 | 8.2315E-03 | -1.3496E-02 |
| x^0 y^2 | -3.8936E-02 | 3.1227E-02 | 4.0045E-02 |
| x^2 y^1 | 2.0903E-04 | -6.5472E-07 | 1.2255E-03 |
| x^0 y^3 | -6.2548E-05 | -7.0809E-05 | -1.3143E-04 |
| x^4 y^0 | -4.8514E-07 | -3.5502E-06 | -7.6265E-05 |
| x^2 y^2 | -3.0158E-05 | 1.5244E-05 | -1.9028E-04 |
| x^0 y^4 | 7.7157E-06 | 2.8686E-05 | -9.2460E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 0 | 0 | tilts first |
| 8 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 22.5 | 0 | 0 | tilts first |
| 11 | 0 | -12.02 | -67.5 | 0 | 0 | decenter first |
| 13 | 0 | 12.02 | 67.5 | 0 | 0 | tilts first |
| 14 | 0 | -4.02 | -90 | 0 | 0 | decenter first |
| 16 | 0 | 4.02 | 90 | 0 | 0 | tilts first |
| 17 | 0 | 3.38 | -90 | 0 | 0 | decenter first |
| 19 | 0 | -3.38 | 90 | 0 | 0 | tilts first |
| 20 | 0 | 10.49 | -90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_middle | height y of the middle ray on the image | field (0, 0) | 0 | mm | 0.01 | printed | printed places Yi, Zi of the surfaces |

## Printed but not compared

- The curves of the aberrations in the drawings.
- The indices at the C, F and g lines.

## Notes

- In the patent the glass between surfaces 3 and 6 and again between 15 and 18 is one block with an
  index that falls away from the first axis: n = n0 (1 - (sqrt(A) R)²/2) with n0 = 1.524437 and
  sqrt(A) = -0.4422E-04 at the d line. At R = 5 mm that is a change of 0.00000004, so the table has
  the constant index n0.
- The patent prints no focal length and no size of the picture. The height on the image divided by
  the tangent of the field is about 15 mm in x and 10 mm in y. So the picture is stretched in one
  direction.
- The other embodiments of the patent are left out: between the last printed distance (1.30 to 1.40
  mm) and the image they have a plate that is drawn but not in the tables.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.003 mm (middle) to 0.005 mm (worst), root mean square.
