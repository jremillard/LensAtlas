# Finder in one block with freeform mirrors, 0.6x

- lens: US5973858A/embodiment-4
- source: US5973858A
- example: numerical embodiment 4
- type: viewfinder
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 10.0
- wavelength_um: 0.58756
- reading: AI

## Description

A viewfinder. The light from an object 1 m away leaves as if it still came from 1 m in front of the
eye, and the eye sees the view smaller than without it. It is one solid block with two curved mirrors inside. The mirrors are tilted and
have no axis of symmetry, only a plane. By Canon, from the patent "Reflecting optical system and
optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 8, diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8), (0, -8), (6, 0), (6, 8), (6, -8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves at -1 diopter, as if from a point 1 m in front of the eye. The last surface is the pupil of the eye.
- Rays are aimed at the stop, the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 16 | 1.7725 / 49.6 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -18.1296299 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 14.5009246 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 16 | air | surface 4 in the patent |
| 8 | sphere | infinity |  | air | stop, surface 5 in the patent |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00244805 | 0.00693463 | 0.00456148 | -7.647810E-04 |
| x^0 y^2 | 9.360970E-04 | 0.0078752 | 0.00470925 | 0.00108323 |
| x^2 y^1 | -1.299510E-04 | -3.503410E-04 | -2.389860E-04 | -7.329320E-04 |
| x^0 y^3 | -1.879580E-04 | -2.073500E-04 | -1.073680E-04 | -4.518180E-04 |
| x^4 y^0 |  | 1.122610E-06 | -4.832480E-07 |  |
| x^2 y^2 |  | -5.506950E-07 | -4.671630E-06 |  |
| x^0 y^4 |  | 1.136820E-06 | -1.110360E-06 |  |
| x^4 y^1 |  | -1.858880E-09 | -7.679390E-08 |  |
| x^2 y^3 |  | 1.997730E-07 | -9.416920E-08 |  |
| x^0 y^5 |  | -7.160090E-08 | -4.964270E-08 |  |
| x^6 y^0 |  | -1.694690E-08 | -6.150510E-09 |  |
| x^4 y^2 |  | -5.265260E-10 | -9.524890E-09 |  |
| x^2 y^4 |  | -3.499800E-08 | -1.838180E-10 |  |
| x^0 y^6 |  | -4.668970E-09 | -3.088510E-09 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 4 | 0 | -8.4497645 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -6.7618922 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | angular magnification, tangent of the half angle between the two leaving middle rays divided by the tangent of the angle that comes in | fields (0, 8) and (0, -8) | 0.6 |  | 0.021 | printed | head of the table |
| m_x | angular magnification in x, tangent of the angle of the leaving middle ray divided by the tangent of the angle that comes in | field (6, 0) | 0.6 |  | 0.021 | printed | head of the table |
| vergence | where the light seems to come from, seen from the pupil of the eye, in 1/m, mean of x and y; negative in front of the eye | field (0, 0) | -1 | 1/m | 0.05 | printed | text |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The text says that the light comes from an object 1 m away and leaves at -1 diopter. The traced
  rays give -1.0 diopter for this object. For an object at infinity they give only -0.65.
- The angular magnification in the traced rays is 0.60 with the object at infinity and 0.58 to 0.59 for this object. The
  patent prints one digit.
- Check: light from these object points was traced through the pupil. Apart from the -1 diopter the
  rays are parallel within 0.4 arc minutes (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
