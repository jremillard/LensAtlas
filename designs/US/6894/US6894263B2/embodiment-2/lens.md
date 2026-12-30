# Document scanner lens with 6 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-2
- source: US6894263B2
- example: numerical embodiment 2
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

- Object at a distance of 238.56 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0187.
- Fields, object height in mm as (x, y): (0, 0), (55.5, 0), (111, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6.8 | air | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.7175144 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 5.6568542 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -5.6568542 | mirror | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.0911688 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -5.0911688 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 3.5355339 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 16.44 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0080122 | -0.0099018 | -0.0039951 | 0.0012113 | -0.011248 | -0.0051051 |
| x^0 y^2 | -0.0057442 | -0.0073438 | -0.0042699 | -0.0068815 | -0.0073105 | 0.0015693 |
| x^2 y^1 | 1.477800E-04 | 8.496800E-05 | -5.258700E-04 | -8.669700E-04 | -9.150300E-05 | 5.951700E-05 |
| x^0 y^3 | 2.477100E-04 | 8.346300E-04 | -3.890000E-04 | -0.0017608 | -2.491800E-04 | 4.723700E-04 |
| x^4 y^0 | 2.614200E-08 | -6.768800E-06 | -1.138800E-05 | -1.046000E-05 | 2.234100E-06 | 5.168300E-07 |
| x^2 y^2 | -5.997300E-06 | -4.671800E-07 | 4.533300E-05 | -6.837800E-05 | -1.516700E-05 | -1.842500E-05 |
| x^0 y^4 | -6.699400E-07 | -1.071700E-05 | 4.402100E-05 | -9.066800E-05 | -3.944100E-06 | 3.467100E-05 |
| x^4 y^1 | 4.746800E-10 | 4.852300E-07 | 3.981800E-07 | -1.879400E-06 | -1.018400E-07 | -9.029700E-08 |
| x^2 y^3 | 1.623700E-07 | -2.593300E-06 | -4.108500E-06 | -3.346800E-06 | 9.087100E-08 | -1.040900E-06 |
| x^0 y^5 | 2.351900E-07 | 3.967400E-07 | -9.622200E-08 | -1.868100E-06 | 1.315000E-06 | 4.965300E-06 |
| x^6 y^0 | -8.838200E-10 | -2.705500E-08 | -1.546600E-09 | -3.540200E-08 | 6.065800E-09 | 9.537400E-09 |
| x^4 y^2 | 9.661600E-11 | -4.666200E-08 | 6.891900E-09 | -1.316000E-07 | -4.058000E-08 | 1.525200E-08 |
| x^2 y^4 | -1.967500E-08 | 1.919900E-07 | 3.484000E-07 | -1.566300E-07 | 1.934400E-07 | 1.311800E-07 |
| x^0 y^6 | 9.130600E-09 | -6.057300E-08 | 3.857600E-07 | 1.780300E-07 | -6.646100E-08 | -7.451100E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.7175144 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -5.6568542 | 90 | 0 | 0 | decenter first |
| 8 | 0 | 5.6568542 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 5.0911688 | -90 | 0 | 0 | decenter first |
| 12 | 0 | -5.0911688 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.5355339 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 41.6 | mm | 0.42 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.004, 0.005, 0.006 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
