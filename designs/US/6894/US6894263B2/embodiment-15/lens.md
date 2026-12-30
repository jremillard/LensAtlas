# Document scanner lens with 6 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-15
- source: US6894263B2
- example: numerical embodiment 15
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

- Object at a distance of 210.46 from surface 1.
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
| 9 | sphere | infinity | 4.5 | air | stop, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.0104076 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -5.3033009 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 4.2426407 | mirror | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 14.54 | air | surface 10 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0020427 | 0.0014498 | -0.0024899 | -6.267300E-04 | -0.0056496 | 0.0035672 |
| x^0 y^2 | -0.0039738 | -0.0024559 | 9.347900E-04 | -0.0013077 | -0.0069421 | 2.276700E-04 |
| x^2 y^1 | 5.860000E-05 | 1.585300E-04 | 7.185700E-05 | -9.927700E-05 | -8.733300E-05 | -2.951900E-05 |
| x^0 y^3 | 1.630400E-04 | 2.345800E-04 | 6.374000E-05 | -9.535800E-06 | 4.510300E-05 | 7.445400E-05 |
| x^4 y^0 | 4.616000E-07 | -1.382700E-06 | 1.044200E-06 | 5.847300E-06 | 2.605600E-06 | -2.356300E-06 |
| x^2 y^2 | -1.307700E-06 | 8.329200E-06 | 2.536600E-05 | 1.131600E-05 | -8.681100E-07 | -3.121300E-06 |
| x^0 y^4 | -9.051200E-06 | -4.840000E-06 | 1.528000E-05 | 1.164400E-06 | -8.871700E-06 | -5.229600E-06 |
| x^4 y^1 | -5.615700E-08 | -2.461300E-07 | 4.762400E-07 | 3.721700E-07 | 2.490600E-07 | 1.931800E-07 |
| x^2 y^3 | -8.201500E-08 | -6.026500E-07 | 8.731100E-07 | 9.810400E-08 | -1.188200E-06 | -1.042800E-06 |
| x^0 y^5 | 4.820100E-07 | -5.989900E-07 | -1.023300E-06 | 4.674300E-07 | 5.370500E-07 | -2.992000E-07 |
| x^6 y^0 | -3.899100E-10 | 1.710900E-09 | 1.086900E-08 | -1.107700E-08 | 3.038900E-09 | 5.895600E-10 |
| x^4 y^2 | 3.088800E-09 | -2.251200E-08 | 3.032200E-08 | 6.202900E-08 | 2.011900E-08 | -1.604000E-08 |
| x^2 y^4 | 2.126500E-09 | -8.103500E-08 | -1.098400E-07 | -1.028800E-07 | 1.274700E-08 | 1.364800E-07 |
| x^0 y^6 | -9.101900E-09 | 1.830100E-08 | -2.149900E-07 | -2.189700E-07 | -2.067500E-08 | 5.368500E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.7175144 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 6.363961 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 3.5355339 | -135 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -135 | 0 | 0 | decenter first |
| 12 | 0 | -6.0104076 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -5.3033009 | -90 | 0 | 0 | decenter first |
| 16 | 0 | 4.2426407 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 37.55 | mm | 0.38 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.002, 0.002, 0.003 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
