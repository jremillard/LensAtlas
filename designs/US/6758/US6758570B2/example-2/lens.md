# Folded camera lens in one prism with crossing light paths, 20.8 x 11.8 degrees, example 2

- lens: US6758570B2/example-2
- source: US6758570B2
- example: Numerical Example 2
- type: camera lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 11.9
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens made from a single block of plastic. The light goes in through one curved face, is
reflected by three free-form mirrors inside, and comes out through another face onto the sensor.
The paths cross inside the block, which keeps it small. A first picture is formed inside between
two of the mirrors. By Canon, from the patent "Reflective optical element, reflective optical
system, image display system, and finder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Yi, Zi and an angle θi, from the middle of the
  stop. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients Cnm, with n the power of x and m the power
  of y (C02 is y², C20 is x²).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5.9), (0, -5.9), (10.4, 0), (10.4, 5.9),
  (10.4, -5.9).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 16 | air | stop, surface R0 in the patent |
| 2 | XY polynomial | infinity | 12 | 1.52996 / 55.8 | surface R1 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -14.7413935 | mirror | mirror inside the prism, surface R2 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 10.3898611 | mirror | mirror inside the prism, surface R3 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -19.3263568 | mirror | mirror inside the prism, surface R4 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -84.33 | -1.9991958 | air | surface R5 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0676921 | -0.0227731 | 0.0146028 | -0.0194744 |
| x^0 y^2 | -0.0271021 | -0.0217579 | 0.00338774 | -0.0256915 |
| x^2 y^1 | -0.00233549 | -4.877690E-04 | -0.00166493 | -2.269180E-04 |
| x^0 y^3 | 2.150310E-04 | -4.843830E-05 | 8.175980E-04 | -7.397990E-05 |
| x^4 y^0 | 2.682860E-04 | 1.910120E-04 | 7.242600E-05 | 1.756720E-05 |
| x^2 y^2 | 1.511960E-04 | 2.195460E-06 | -5.180470E-04 | 6.766740E-06 |
| x^0 y^4 | 3.568300E-04 | 6.680970E-06 | 7.500060E-05 | 1.243640E-06 |
| x^4 y^1 | -9.530780E-07 | 9.608830E-07 | 7.557790E-05 | 1.760710E-06 |
| x^2 y^3 | -5.051280E-06 | 2.668060E-06 | 1.372480E-04 | 1.748360E-06 |
| x^0 y^5 | 1.688890E-05 | 7.201650E-07 | -1.205930E-05 | 4.859740E-08 |
| x^6 y^0 | 4.153000E-07 | 3.520920E-07 | 4.284380E-07 | -3.900730E-08 |
| x^4 y^2 | 2.082450E-06 | 4.743230E-07 | 1.993630E-05 | -2.238900E-07 |
| x^2 y^4 | -7.343110E-06 | -3.075630E-07 | 4.769660E-05 | -4.160330E-07 |
| x^0 y^6 | -1.356450E-06 | -2.781010E-08 | -1.172770E-05 | -9.388610E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -4.7890518 | 12 | 0 | 0 | decenter first |
| 7 | 0 | -5.9988988 | 53 | 0 | 0 | decenter first |
| 9 | 0 | 8.2047081 | 23 | 0 | 0 | decenter first |
| 11 | 0 | 0.0040069 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h_R2 | width of the light on R2, in the plane of the drawing | fields (0, 5.9) and (0, -5.9), full stop | 12.48 | mm | 0.15 | printed | text, maximum effective diameter ea |
| h_R3 | width of the light on R3, in the plane of the drawing | fields (0, 5.9) and (0, -5.9), full stop | 3.21 | mm | 0.17 | printed | text, minimum effective diameter |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angles θ of the patent count counterclockwise. The light first runs along z.
- Check: the full beam meets within 38 to 132 um (rms diameter) over the field; the picture is
  about 4.3 x 2.4 mm. This is about as sharp as example 1.
- Correction: C21 of R1 (x² y) is printed as 2.33549e-03. Used here: -2.33549e-03. With the
  printed sign the light meets only within 0.27 to 0.94 mm, with the minus within 0.04 to 0.13 mm.
  No other change of a single digit or sign comes close.
- C24 of R4 is printed "-416033e-07" and read as -4.16033e-07. The radius of R5 is printed as "r8
  = -84.330".
- Focal length: not printed. About 11.9 mm in this trace, F/2.0.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
