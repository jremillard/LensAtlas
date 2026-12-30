# Document scanner lens with 5 freeform mirrors in one hollow block, 222 mm wide, 0.1647x

- lens: US6894263B2/embodiment-10
- source: US6894263B2
- example: numerical embodiment 10
- type: reproduction lens
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- magnification: -0.1647
- numerical_aperture: 0.0187
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a flat document scanner. It pictures a line of 222 mm on a line of sensors. There is no
glass in it: five curved mirrors stand on the inner walls of a hollow block, and the light goes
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

- Object at a distance of 233.54 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0187.
- Fields, object height in mm as (x, y): (0, 0), (55.5, 0), (111, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -7.4246212 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 3.5355339 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 5 | air | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -6.363961 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.3033009 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -3.5355339 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 16.17 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.078900E-05 | 0.0051369 | -0.0065071 | -0.0048178 | -0.0042423 |
| x^0 y^2 | -0.003997 | -0.0054782 | -0.0062734 | -0.0023922 | -0.0032644 |
| x^2 y^1 | -2.258500E-04 | -3.623800E-04 | 1.608800E-04 | 3.789700E-04 | -1.088200E-05 |
| x^0 y^3 | -5.142700E-05 | -7.447800E-05 | 3.888000E-05 | -3.281200E-04 | -5.166700E-04 |
| x^4 y^0 | 4.858400E-06 | 6.224300E-07 | -3.207200E-06 | -9.210500E-06 | 7.139900E-07 |
| x^2 y^2 | 1.663700E-06 | -8.682300E-06 | -5.889600E-06 | -1.411100E-05 | -2.094600E-05 |
| x^0 y^4 | 1.098400E-06 | 9.731900E-06 | 6.471800E-06 | 7.567600E-08 | 1.892700E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 7.4246212 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 3.5355339 | -45 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 10 | 0 | -6.363961 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -5.3033009 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.5355339 | 135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.28 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 37.9 | mm | 0.38 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The sign of C04 at surface 3 is printed the other way round. With the printed one the rays only
  meet within 0.11 mm, with this one within 0.02 mm, also at the ends of the line.
- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.011, 0.011, 0.020 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
