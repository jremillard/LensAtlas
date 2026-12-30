# Document scanner lens with 5 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-14
- source: US6894263B2
- example: numerical embodiment 14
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

- Object at a distance of 205.31 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.0187.
- Fields, object height in mm as (x, y): (0, 0), (55.5, 0), (111, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.5 | air | surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.2225397 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 5.3033009 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.5455844 | mirror | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 3.6 | air | stop, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.0911688 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -3.5355339 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 19.93 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0010191 | -9.228000E-04 | -0.0063341 | 0.0066006 | 0.0015832 |
| x^0 y^2 | -0.0077942 | -0.0072728 | 0.0031883 | -0.0085808 | -0.013035 |
| x^2 y^1 | 6.226000E-05 | 3.220800E-04 | 4.874900E-04 | 2.222700E-04 | 1.321300E-04 |
| x^0 y^3 | 1.534000E-04 | -4.203000E-04 | -6.120300E-04 | -4.539900E-04 | -1.285500E-04 |
| x^4 y^0 | 2.058600E-06 | -6.774100E-06 | -6.145100E-06 | 4.085300E-06 | 1.134400E-05 |
| x^2 y^2 | -9.224100E-07 | 8.238200E-06 | 2.979400E-05 | 3.361000E-05 | -6.427900E-06 |
| x^0 y^4 | -7.674200E-06 | -2.049100E-05 | 3.810500E-05 | -1.128600E-05 | -7.710400E-06 |
| x^4 y^1 | -1.389400E-07 | -3.946000E-07 | 9.121500E-07 | 9.008800E-07 | 1.186100E-06 |
| x^2 y^3 | -3.046200E-08 | -2.536100E-06 | 1.072900E-06 | 2.714100E-06 | 1.122700E-07 |
| x^0 y^5 | 3.277300E-07 | -4.844700E-07 | -2.781500E-06 | -1.537200E-05 | -2.988800E-06 |
| x^6 y^0 | -2.456600E-09 | -1.071300E-08 | 2.123200E-08 | -6.395000E-08 | 1.948000E-08 |
| x^4 y^2 | 8.390700E-09 | -8.163200E-08 | 7.561100E-08 | 1.861400E-07 | 1.074500E-07 |
| x^2 y^4 | 8.806100E-10 | -3.834700E-07 | -1.056400E-07 | -4.592400E-09 | -5.633300E-08 |
| x^0 y^6 | 1.010500E-08 | -9.718100E-08 | -3.006800E-06 | -1.514500E-06 | 3.134500E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -6.2225397 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 5.3033009 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 2.5455844 | -135 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -135 | 0 | 0 | decenter first |
| 12 | 0 | -5.0911688 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.5355339 | 135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 39.96 | mm | 0.4 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The Z of the original is printed 205.31 without its minus sign.
- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.016, 0.064, 0.258 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
