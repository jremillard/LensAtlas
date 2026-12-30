# Five freeform mirrors in air, 13 x 10 degrees

- lens: US6204978B1/embodiment-6
- source: US6204978B1
- example: embodiment 6
- type: camera lens, folded
- elements: 0
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 8.2
- wavelength_um: 0.58756
- reading: AI

## Description

A lens only from five curved mirrors in air. There is no color error. All mirrors are tilted and
have no axis of symmetry, only a plane. Together the picture is sharp in all directions, although
each mirror alone bends light more strongly in one direction than in the other. By Canon, from the
patent "Optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 1.6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 6.6), (0, -6.6), (4.9, 0), (4.9, 6.6), (4.9,
  -6.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -27.393 | -15.0365986 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 9.6582613 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.6620755 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 11.5950212 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -9.3953502 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.033073 | -0.0577367 | 0.0563609 | -0.0459107 |
| x^0 y^2 | 0.0390732 | -0.0432978 | 0.0443673 | -0.0367375 |
| x^2 y^1 | 0.00822484 | 0.00323236 | -0.00744404 | 0.00267545 |
| x^0 y^3 | 0.00203439 | -2.206390E-04 | 0.00292625 | 1.255970E-04 |
| x^4 y^0 | -0.00225243 | -2.166060E-04 | 6.094520E-04 | -1.118840E-04 |
| x^2 y^2 | 0.00267767 | -8.201030E-04 | -1.373330E-05 | 5.271730E-05 |
| x^0 y^4 | 5.357850E-05 | -1.515300E-04 | 5.937310E-04 | -1.187300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 4 | 0 | -5.4668732 | -5 | 0 | 0 | decenter first |
| 6 | 0 | -2.5948774 | -15 | 0 | 0 | decenter first |
| 8 | 0 | -5.0024841 | -15 | 0 | 0 | decenter first |
| 10 | 0 | -3.0999972 | -5 | 0 | 0 | decenter first |
| 12 | 0 | -3.4267761 | -20 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- In the text of the patent the coefficients of this table are out of order: names and numbers do
  not stand side by side. Both ways to put them together were traced for every surface. Only one
  gives a sharp picture, and it is used.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.002 to 0.007 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
