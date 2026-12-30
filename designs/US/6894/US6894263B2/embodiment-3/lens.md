# Document scanner lens with 6 freeform mirrors in one hollow block, 222 mm wide, 0.1653x

- lens: US6894263B2/embodiment-3
- source: US6894263B2
- example: numerical embodiment 3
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

- Object at a distance of 211 from surface 1.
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
| 3 | XY polynomial | infinity | -7.2831998 | mirror | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 7.9903066 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.131728 | mirror | stop, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 8.8388348 | mirror | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -7.0710678 | mirror | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.2426407 | mirror | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 19 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -9.093100E-04 | -0.0040612 | -0.007356 | -4.400800E-04 | -0.0054648 | 0.0020507 |
| x^0 y^2 | -0.002401 | -0.0057894 | -0.0047063 | -0.0021158 | -0.0065251 | -0.0021803 |
| x^2 y^1 | 1.062200E-04 | 3.898400E-04 | 1.480700E-04 | -2.991500E-05 | 2.630600E-05 | 8.030500E-05 |
| x^0 y^3 | 1.132000E-04 | 3.024400E-04 | 4.888000E-05 | -1.443700E-04 | 3.343200E-05 | 1.265500E-04 |
| x^4 y^0 | -4.867200E-07 | -4.623800E-06 | 1.358700E-06 | 5.733100E-06 | 2.092600E-06 | -2.063100E-06 |
| x^2 y^2 | -9.008200E-06 | -1.227000E-05 | 1.106700E-05 | 1.046700E-05 | -2.585900E-06 | -1.275900E-05 |
| x^0 y^4 | -8.370200E-07 | -1.259000E-05 | -4.928700E-06 | 2.760400E-06 | -5.354400E-06 | -2.943000E-05 |
| x^4 y^1 | -3.941400E-08 | -1.587800E-07 | 1.745800E-07 | 4.223700E-07 | 4.804000E-08 | 8.323300E-08 |
| x^2 y^3 | 2.899200E-07 | -1.356600E-06 | -3.059000E-07 | 2.359000E-07 | -1.520500E-07 | 6.037800E-07 |
| x^0 y^5 | 8.219800E-07 | 2.327300E-06 | 2.521600E-07 | -1.102800E-07 | 3.543300E-07 | -1.096600E-06 |
| x^6 y^0 | -1.973900E-10 | 2.831600E-09 | 5.518200E-10 | 1.719700E-09 | 3.521400E-09 | -1.733500E-10 |
| x^4 y^2 | 3.978600E-09 | 6.442500E-09 | 1.499900E-08 | 1.025000E-08 | -7.444000E-09 | -2.160900E-08 |
| x^2 y^4 | -1.522400E-08 | -1.513400E-07 | -4.762800E-08 | 1.613900E-09 | 4.474400E-08 | 1.362700E-07 |
| x^0 y^6 | -4.762400E-08 | -1.278200E-07 | -7.453900E-09 | -3.480100E-08 | -1.645200E-08 | 6.570900E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -7.2831998 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 7.9903066 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 8.131728 | 90 | 0 | 0 | decenter first |
| 10 | 0 | -8.8388348 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -7.0710678 | -90 | 0 | 0 | decenter first |
| 14 | 0 | 4.2426407 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x1 | distance between the middle of the image line and its end, x of the middle ray | object point (111, 0) | 18.35 | mm | 0.37 | printed | magnification and read width in the head of the table |
| f | reduced focal length: height of a ray that comes in parallel to the axis, divided by the tangent of its angle to the middle ray behind the last surface | ray close to the axis, in y | 36.7 | mm | 0.37 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The printed angles alternate in sign from mirror to mirror. The tilts here follow from the
  places of the surfaces with the law of reflection and have the printed size. The z axis of every
  second mirror points against the light, as the signs of the coefficients demand. All other
  choices give no picture.
- Correction: three misprints of the table are corrected. Surface 7 in the patent, C_20: -5.4648e-3 for
  5.4648e-3. Surface 4, C_03: 3.0244e-4 for 8.0244e-4, and C_05: 2.3273e-6 for -2.3273e-6. As printed
  the picture is blurred by some tenths of a millimeter. With these three it is sharp over the
  whole line, and the size of the picture and the printed focal length follow. Any other pair of
  changed digits or signs gives at least 80 times more blur.
- Check: cones of light through the middle of the stop with the printed aperture were traced from
  the middle, the half and the end of the line. They meet within 0.002, 0.003, 0.002 mm (rms
  diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
