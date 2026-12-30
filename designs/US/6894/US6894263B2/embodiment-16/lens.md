# Document scanner lens with 6 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-16
- source: US6894263B2
- example: numerical embodiment 16
- type: reproduction lens
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- magnification: -0.1653
- numerical_aperture: 0.0187
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a flat document scanner. It pictures a line of 222 mm on a line of sensors. There is no
glass in it: six curved mirrors stand on the inner walls of a hollow block, and the light goes
between them. The mirrors are tilted and have no axis of symmetry, only a plane. By Canon, from
the patent "Image reading imaging optical system and image reading apparatus using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the places Y, Z of the surfaces and their angles. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 239.61 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.0187.
- Fields, object height in mm as (x, y): (0, 0), (55.5, 0), (111, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.2831998 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 7.0710678 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.8890873 | mirror | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 6 | air | stop, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.363961 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -5.6568542 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 4.2426407 | mirror | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 10.39 | air | surface 10 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0019499 | 3.287100E-04 | -0.0045083 | 0.0014253 | -0.0058559 | -0.003012 |
| x^0 y^2 | -0.0048976 | -0.0037198 | 8.971800E-04 | -7.392000E-04 | -0.0071121 | -7.348700E-04 |
| x^2 y^1 | 5.058000E-05 | 2.156900E-04 | 1.952000E-04 | -1.023000E-04 | -1.493800E-04 | -6.631100E-05 |
| x^0 y^3 | 1.527300E-04 | 2.013700E-04 | 5.544100E-05 | 2.873400E-05 | 3.199800E-05 | 2.498400E-06 |
| x^4 y^0 | 8.745900E-07 | -3.419500E-06 | -5.005900E-06 | -4.749600E-06 | -1.799000E-06 | -5.250700E-06 |
| x^2 y^2 | -8.212500E-07 | 3.801400E-06 | 1.606300E-05 | 1.072800E-06 | -9.613600E-06 | -1.680400E-05 |
| x^0 y^4 | -1.053000E-05 | -1.316200E-05 | 1.758700E-05 | 3.970600E-06 | -1.032900E-05 | -9.038500E-06 |
| x^4 y^1 | -1.759300E-08 | 8.594000E-09 | -1.142300E-07 | -3.447800E-07 | 1.360800E-07 | 2.138500E-08 |
| x^2 y^3 | 3.045100E-08 | 2.254700E-07 | 1.376700E-06 | 9.033300E-07 | 5.310700E-07 | 1.517200E-06 |
| x^0 y^5 | 3.668100E-07 | -1.514200E-06 | -8.985500E-07 | 5.204500E-07 | -6.109400E-07 | -2.889500E-06 |
| x^6 y^0 | 8.546800E-11 | -2.676300E-09 | 2.248200E-09 | -2.862100E-09 | 1.058000E-08 | 1.737800E-08 |
| x^4 y^2 | -3.284500E-10 | 2.157500E-09 | -1.468900E-08 | 1.420000E-08 | 2.565000E-08 | 9.527300E-09 |
| x^2 y^4 | -4.111000E-10 | 4.108700E-08 | 7.113000E-08 | -1.087000E-07 | -2.554200E-07 | -4.445500E-07 |
| x^0 y^6 | -2.823100E-09 | 2.970700E-08 | -1.087300E-07 | -6.171400E-08 | 1.421100E-07 | 7.826100E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -7.2831998 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 7.0710678 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 3.8890873 | -135 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -135 | 0 | 0 | decenter first |
| 12 | 0 | -6.363961 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -5.6568542 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -4.2426407 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 43.13 | mm | 0.43 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.001, 0.002, 0.003 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
