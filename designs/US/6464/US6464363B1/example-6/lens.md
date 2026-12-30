# Folded camera lens with freeform prisms, 5 mm, F/2.8

- lens: US6464363B1/example-6
- source: US6464363B1
- example: Example 6, in text.md
- type: camera lens, folded
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- half_field_deg: 31.4
- wavelength_um: 0.58756
- reading: AI

## Description

A small lens for an electronic camera. A mirror that changes its shape behind a plastic prism with
free curved faces focuses the picture, so no part moves. By Olympus, from the patent "Variable
mirror, optical apparatus and decentered optical system which include variable mirror, variable-
optical characteristic optical element or combination thereof".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter 1.786.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.13), (0, -20.13), (26.05, 0), (26.05,
  20.13), (26.05, -20.13).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -29.32 | 1.5 | 1.487 / 70.4 | surface 1 in the patent |
| 2 | sphere | 7.88 | 1 | air | surface 2 in the patent |
| 3 | sphere | 7.65 | 2.25 | 1.7305 / 37.4 | surface 3 in the patent |
| 4 | sphere | -163.55 | 0.5 | air | surface 4 in the patent |
| 5 | sphere | -35.71 | 1.5 | 1.6292 / 58.5 | surface 5 in the patent |
| 6 | sphere | 7.47 | 9.93 | air | surface 6 in the patent |
| 7 | sphere | infinity | 1.99 | air | stop, surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.0998323 | 1.5254 / 56.2 | surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 2.5237514 | air | surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -2.521722 | mirror | mirror that changes its shape, surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -7.3059314 | 1.5254 / 56.2 | surface 11 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 2.6483047 | mirror | mirror inside the prism, surface 12 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0.948375 | air | surface 13 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0 | air | surface 14 in the patent |
| 22 | sphere | infinity | 0.9 | 1.5163 / 64.1 | surface 15 in the patent |
| 23 | sphere | infinity | 0.1 | air | surface 16 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0019234 | -0.029392 | -0.020132 | -0.029392 | -0.0078643 | 0.025984 |
| x^0 y^2 | -0.039578 | -0.032309 | -0.025665 | -0.032309 | -0.021051 | -0.01375 |
| x^2 y^1 | -0.0047508 | -0.0015549 | 2.452400E-04 | -0.0015549 | -0.0029543 | -0.011378 |
| x^0 y^3 | -0.0079599 | -6.864400E-04 | -7.470100E-04 | -6.864400E-04 | -5.698100E-04 | -0.0019427 |
| x^4 y^0 | -1.895400E-04 | -2.843300E-04 | 7.797800E-05 | -2.843300E-04 | -6.477900E-05 | 0.0011354 |
| x^2 y^2 | -8.951200E-04 | 2.352500E-04 | -1.906800E-04 | 2.352500E-04 | -6.671400E-05 | 8.486000E-04 |
| x^0 y^4 | -9.050700E-04 | -1.817200E-04 | -8.259300E-06 | -1.817200E-04 | -2.057500E-05 | 9.846300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 11.41 | 0 | 0 | decenter first |
| 10 | 0 | 0.6619746 | -23.42 | 0 | 0 | decenter first |
| 12 | 0 | -1.1605512 | -0.1 | 0 | 0 | decenter first |
| 14 | 0 | 1.1649542 | 0.1 | 0 | 0 | decenter first |
| 16 | 0 | -4.0177066 | 28.66 | 0 | 0 | decenter first |
| 18 | 0 | -2.3288371 | 52.73 | 0 | 0 | decenter first |
| 20 | 0 | 0.3055894 | -17.7 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.009 to
  0.042 mm (rms diameter).
- Focal length: the text gives 5 mm. Rays close to the axial ray give 5.759 mm in x and 5.532 mm
  in y, so it is not compared.
- A face that is used more than once has a row for each pass.
- This is the wide end of a zoom lens with focal lengths from 5 to 10 mm. The patent prints the
  same distances for all three positions, which cannot be right, so only the wide end is given
  here.
- The places of the prism faces count from the end of the distance behind the stop, 1.99 mm. With
  this the picture is sharp.
- Misprint: C_8 of FFS1 is printed as "-4 7508 x 10^-3", read as -4.7508 x 10^-3.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
