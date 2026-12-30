# Document scanner lens with 5 freeform mirrors in one hollow block, 222 mm wide, 0.1649x

- lens: US6894263B2/embodiment-9
- source: US6894263B2
- example: numerical embodiment 9
- type: reproduction lens
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- magnification: -0.1649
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

- Object at a distance of 227.5 from surface 1.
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
| 3 | XY polynomial | infinity | -6.7175144 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 3.5355339 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 6 | air | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.4246212 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 7.0710678 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -3.5355339 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 25 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0070111 | -0.012171 | -0.0076579 | 0.0027881 | -0.0048503 |
| x^0 y^2 | -0.0023768 | -0.0030863 | -0.0043326 | -0.0032687 | -0.0053385 |
| x^2 y^1 | 1.855800E-04 | 2.090500E-05 | -2.648200E-04 | -1.822800E-05 | 4.999400E-05 |
| x^0 y^3 | 5.114500E-05 | 1.270500E-04 | 3.897900E-05 | 3.326200E-05 | -1.292800E-05 |
| x^4 y^0 | -5.725600E-07 | -9.751300E-06 | -5.146900E-06 | -1.204400E-06 | 1.809700E-06 |
| x^2 y^2 | 1.307500E-06 | 2.525300E-06 | 1.180600E-05 | 9.337500E-06 | -5.396600E-06 |
| x^0 y^4 | -1.854700E-06 | -7.854400E-06 | -2.126600E-06 | 4.531800E-06 | 3.408300E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.7175144 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -3.5355339 | 45 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 10 | 0 | -7.4246212 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -7.0710678 | 90 | 0 | 0 | decenter first |
| 14 | 0 | 3.5355339 | -135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.3 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 38.8 | mm | 0.39 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The distance to the original is printed 217.50 as a place and 227.50 as a distance. The distance
  is used: only with it the lens has the printed magnification.
- The C20 of surface 6 is printed "-7.6579-3" and read as -7.6579e-3.
- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.009, 0.017, 0.024 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
