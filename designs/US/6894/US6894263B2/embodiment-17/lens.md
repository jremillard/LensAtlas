# Document scanner lens with 6 freeform mirrors in one hollow block, 305 mm wide, 0.22028x

- lens: US6894263B2/embodiment-17
- source: US6894263B2
- example: numerical embodiment 17
- type: reproduction lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- magnification: -0.22028
- numerical_aperture: 0.0201
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a flat document scanner. It pictures a line of 305 mm on a line of sensors. There is no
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

- Object at a distance of 4 from surface 1, in a medium with the index 1.5, the glass plate that carries the original.
- Stop: surface 10.
- Numerical aperture at the object 0.0201.
- Fields, object height in mm as (x, y): (0, 0), (76.25, 0), (152.5, 0).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 195 | air | surface 2 in the patent |
| 2 | sphere | infinity | 10 | air | surface 3 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.0710678 | mirror | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.4852814 | mirror | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -4.2426407 | mirror | surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 5 | air | stop, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 7.0710678 | mirror | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -8.131728 | mirror | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 7.0710678 | mirror | surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.7 | 1.5 | surface 11 in the patent |
| 19 | sphere | infinity | 19.7 | air | surface 12 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0022522 | -0.0029139 | -0.010503 | -0.012225 | -0.0069135 | 0.0043524 |
| x^0 y^2 | -0.004637 | -0.0079557 | -0.0073984 | -0.012363 | -0.0079876 | 8.224000E-04 |
| x^2 y^1 | 4.604500E-05 | 2.251300E-04 | 4.416200E-05 | 6.985200E-05 | 1.175500E-04 | 4.468200E-05 |
| x^0 y^3 | 4.795600E-05 | -1.935400E-05 | -8.904000E-05 | -2.320900E-04 | 2.893200E-05 | 1.318700E-04 |
| x^4 y^0 | 8.069100E-08 | -3.157100E-06 | -1.785500E-06 | 2.002900E-06 | 8.140300E-07 | -7.962600E-07 |
| x^2 y^2 | -6.407500E-07 | 1.150000E-06 | -5.657100E-07 | -1.460800E-05 | -1.726800E-06 | 3.647300E-06 |
| x^0 y^4 | -3.877800E-07 | -1.766100E-07 | -3.314200E-06 | -2.222900E-05 | -2.142200E-06 | -6.731500E-06 |
| x^4 y^1 | -1.231300E-09 | 2.171800E-10 | -1.887900E-08 | 3.824600E-07 | 2.785100E-08 | -1.538300E-08 |
| x^2 y^3 | -3.662600E-09 | 1.922600E-07 | 2.815500E-07 | 1.237200E-06 | 2.387000E-07 | 5.721900E-08 |
| x^0 y^5 | -2.637300E-08 | -2.715500E-07 | -1.172800E-07 | -3.550200E-07 | 1.513500E-07 | 2.966300E-07 |
| x^6 y^0 | -4.406600E-12 | -2.204400E-10 | -3.687400E-10 | -1.309200E-08 | -1.046400E-11 | 2.575200E-19 |
| x^4 y^2 | -1.027500E-10 | -3.227200E-09 | -3.497700E-10 | -2.309600E-08 | -1.659300E-09 | 1.279200E-19 |
| x^2 y^4 | 9.502100E-10 | 1.039300E-08 | 6.606800E-09 | 6.215700E-08 | -1.057700E-09 | 1.436800E-09 |
| x^0 y^6 | -4.136800E-10 | -1.709800E-08 | -1.299500E-08 | -1.599500E-07 | -2.603700E-09 | -4.256700E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -7.0710678 | -90 | 0 | 0 | decenter first |
| 7 | 0 | 8.4852814 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 4.2426407 | -135 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 135 | 0 | 0 | decenter first |
| 13 | 0 | 7.0710678 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 8.131728 | 90 | 0 | 0 | decenter first |
| 17 | 0 | -7.0710678 | 45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (152.5, 0) | 33.59 | mm | 0.67 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 49 | mm | 0.49 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.007, 0.013, 0.013 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
