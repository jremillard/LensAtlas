# Document scanner lens with 6 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-11
- source: US6894263B2
- example: numerical embodiment 11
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

- Object at a distance of 212.23 from surface 1.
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
| 3 | XY polynomial | infinity | -6.7175144 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 6.363961 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.5355339 | mirror | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -5 | air | stop, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.363961 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -5.3033009 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 3.5355339 | mirror | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 17.77 | air | surface 10 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0014891 | -0.005445 | -0.010196 | -0.0011953 | -0.006366 | -7.971400E-04 |
| x^0 y^2 | -0.0035436 | -0.0048426 | -0.0041294 | -0.0034497 | -0.0065017 | -5.033000E-04 |
| x^2 y^1 | 4.023600E-05 | 2.536300E-04 | 1.910000E-04 | 6.280100E-05 | 1.052800E-04 | 1.268400E-04 |
| x^0 y^3 | 7.041700E-05 | 1.270200E-04 | 1.923200E-04 | 3.361300E-04 | 3.122400E-04 | 3.828000E-04 |
| x^4 y^0 | 2.729400E-08 | -9.246500E-06 | -5.874100E-06 | -1.538800E-06 | -1.528700E-06 | -5.910000E-06 |
| x^2 y^2 | 5.203200E-08 | -2.934400E-06 | 4.173100E-06 | 1.250600E-05 | -7.824200E-06 | -2.887100E-05 |
| x^0 y^4 | -2.814700E-06 | -5.770600E-06 | -2.053200E-06 | 2.349300E-06 | 7.382300E-06 | -1.247400E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.7175144 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 6.363961 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 3.5355339 | 45 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 12 | 0 | 6.363961 | -90 | 0 | 0 | decenter first |
| 14 | 0 | -5.3033009 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -3.5355339 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 38.4 | mm | 0.77 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Correction: two misprints of the table are corrected. The place Y of the image plane is -12.00 for
  12.00: the light arrives there. Surface 5 in the patent, C_40: -5.8741e-6 for 5.8741e-6. Then the
  picture is sharp over the whole line.
- The printed magnification, -0.1749, does not fit the table: the traced picture of the line is
  18.34 mm long on each side, which is a magnification of -0.1653, the value of most other
  embodiments. That value is used here.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.009, 0.008, 0.015 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
