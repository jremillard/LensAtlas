# Finder in one block with freeform mirrors, 0.5x

- lens: US5973858A/embodiment-5
- source: US5973858A
- example: numerical embodiment 5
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
eye, and the eye sees the view smaller than without it. It is one solid block with four curved mirrors inside. The mirrors are tilted and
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
- Stop: surface 12, diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8), (0, -8), (6, 0), (6, 8), (6, -8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves at -1 diopter, as if from a point 1 m in front of the eye. The last surface is the pupil of the eye.
- Rays are aimed at the stop, the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 22 | 1.7725 / 49.6 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -27.7114065 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 17.3205081 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -17.320254 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 13.8564065 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 16 | air | surface 6 in the patent |
| 12 | sphere | infinity |  | air | stop, surface 7 in the patent |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00329925 | 0.00202727 | 8.775050E-04 | 0.00213432 | 0.00197253 | -0.00222479 |
| x^0 y^2 | -3.006940E-04 | 0.00238149 | 0.00350273 | 0.00912745 | 0.00400484 | -9.593740E-04 |
| x^2 y^1 | 1.380800E-05 | -6.444510E-05 | -2.430740E-05 | 1.742960E-04 | 1.107980E-04 | 1.724650E-04 |
| x^0 y^3 | -1.118820E-05 | -2.154610E-05 | -1.137380E-05 | 7.966820E-05 | 2.396620E-05 | -2.233330E-05 |
| x^4 y^0 | 1.804980E-06 | 2.815850E-06 | 3.083020E-06 | 1.153300E-06 | -9.024570E-07 | -1.766630E-06 |
| x^2 y^2 | 7.363500E-06 | 2.719660E-06 | -4.129680E-06 | -1.537490E-05 | -5.847820E-06 | -1.250450E-05 |
| x^0 y^4 | -1.781380E-06 | -7.925960E-07 | -3.787110E-07 | 2.110670E-06 | 8.883440E-07 | 4.214720E-06 |
| x^4 y^1 |  | 9.206290E-08 | 1.964430E-07 | -4.091780E-08 | -8.229480E-08 |  |
| x^2 y^3 |  | -4.540000E-08 | -1.733560E-07 | -1.568280E-06 | -3.714320E-07 |  |
| x^0 y^5 |  | 4.001840E-08 | 7.784980E-08 | 5.359010E-07 | 2.779670E-08 |  |
| x^6 y^0 |  | 2.076000E-10 | -1.193880E-08 | -3.114470E-08 | -1.342000E-08 |  |
| x^4 y^2 |  | -3.319280E-09 | -1.137340E-08 | -3.321780E-08 | 2.097670E-09 |  |
| x^2 y^4 |  | 3.175810E-09 | 1.502500E-08 | 9.323430E-08 | 2.026700E-08 |  |
| x^0 y^6 |  | -7.275490E-11 | -8.935090E-10 | 9.636730E-09 | 1.904420E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 4 | 0 | -15.9975639 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -10 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -9.99956 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -8 | 30 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | angular magnification, tangent of the half angle between the two leaving middle rays divided by the tangent of the angle that comes in | fields (0, 8) and (0, -8) | 0.5 |  | 0.021 | printed | head of the table |
| m_x | angular magnification in x, tangent of the angle of the leaving middle ray divided by the tangent of the angle that comes in | field (6, 0) | 0.5 |  | 0.021 | printed | head of the table |
| vergence | where the light seems to come from, seen from the pupil of the eye, in 1/m, mean of x and y; negative in front of the eye | field (0, 0) | -1 | 1/m | 0.05 | printed | text |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The place Y of surfaces 3 and 4 is printed -17.32. The printed distances and the law of
  reflection give -27.71, and this is used. The magnification is then the printed one.
- The text says that the light comes from an object 1 m away and leaves at -1 diopter. The traced
  rays give -1.0 diopter for this object. For an object at infinity they give only -0.8.
- The angular magnification in the traced rays is 0.50 with the object at infinity and 0.48 to 0.49 for this object. The
  patent prints one digit.
- Check: light from these object points was traced through the pupil. Apart from the -1 diopter the
  rays are parallel within 0.2 arc minutes (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
