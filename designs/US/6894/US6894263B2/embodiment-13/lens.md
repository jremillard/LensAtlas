# Document scanner lens with 5 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-13
- source: US6894263B2
- example: numerical embodiment 13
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

- Object at a distance of 220.44 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0187.
- Fields, object height in mm as (x, y): (0, 0), (55.5, 0), (111, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.8 | air | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.4346717 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 3.2526912 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 3.7 | air | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -6.2225397 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.3033009 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -3.1819805 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 19.6 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0019618 | 0.0015647 | -0.0045515 | 5.830100E-04 | -0.0043172 |
| x^0 y^2 | -0.0054809 | -0.0064075 | -0.0025558 | -0.0016417 | -0.0062829 |
| x^2 y^1 | 5.173500E-05 | 1.210000E-04 | -1.162300E-04 | -3.485600E-04 | -2.260900E-04 |
| x^0 y^3 | 3.433700E-05 | 5.623600E-05 | -9.233700E-06 | -1.658400E-04 | -7.299300E-05 |
| x^4 y^0 | 1.945800E-06 | -2.261400E-06 | -6.204200E-06 | -3.430200E-06 | 4.312800E-06 |
| x^2 y^2 | 3.671200E-06 | 1.088600E-05 | 2.515700E-05 | 1.336000E-05 | -1.042800E-05 |
| x^0 y^4 | -3.600400E-06 | -1.159100E-05 | -1.027700E-05 | -4.977900E-05 | -3.615300E-05 |
| x^4 y^1 | -1.225700E-07 | 5.275100E-07 | 5.055100E-07 | 8.941500E-07 | 4.286700E-07 |
| x^2 y^3 | -1.668300E-08 | -7.763200E-08 | 1.472700E-06 | 2.560600E-06 | 9.364700E-07 |
| x^0 y^5 | 2.687700E-07 | 1.180400E-06 | 1.268200E-06 | -6.667200E-07 | -8.425100E-07 |
| x^6 y^0 | -2.959700E-09 | -1.824200E-08 | -2.867800E-09 | -9.689300E-09 | -3.882000E-09 |
| x^4 y^2 | 9.777200E-09 | 6.042000E-08 | -2.143500E-07 | -3.544800E-08 | 3.485900E-08 |
| x^2 y^4 | -2.227200E-08 | -7.730400E-08 | -3.781300E-08 | 7.210000E-08 | 1.589100E-07 |
| x^0 y^6 | -2.495400E-08 | -1.467800E-07 | 3.180700E-07 | 3.597100E-07 | -1.174500E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.4346717 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -3.2526912 | 45 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 10 | 0 | 6.2225397 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 5.3033009 | -90 | 0 | 0 | decenter first |
| 14 | 0 | -3.1819805 | 135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 37.69 | mm | 0.38 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The distance to the original is printed 220.44 as a place and 220.14 as a distance. The place is
  used.
- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.007, 0.017, 0.065 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
