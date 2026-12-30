# Folded camera lens with 4 freeform mirrors and crossing light, 63.2 x 49.6 degrees

- lens: US6268963B1/embodiment-2
- source: US6268963B1
- example: numerical value embodiment 2
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 37.6
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by four
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. The way of the light crosses itself, which makes the block small. A
plate stands in front of the sensor. By Canon, from the patent "Optical system having a reflecting
surface".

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
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 1.2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 31.6), (0, -31.6), (24.8, 0), (24.8, 31.6),
  (24.8, -31.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.1 | air | stop, surface 1 in the patent |
| 2 | sphere | 9.091 | 6.5 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -5.0771373 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 13.0676079 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -5.592562 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 6.108002 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 37.333 | 1.1 | air | surface 7 in the patent |
| 13 | sphere | infinity | 4 | 1.51683 / 64.15 | surface 8 in the patent |
| 14 | sphere | infinity | 1 | air | surface 9 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| a | -3.58426 | -6.89202 | -8.49766 | 26.766 |
| b | 10.1124 | 6.71475 | 13.5269 | 16.9261 |
| t (deg) | 8.94965 | 86.6201 | -0.431604 | -23.9175 |
| x^2 y^1 | -3.573820E-04 | -0.00718557 | 0.00151762 | 8.267510E-04 |
| x^0 y^3 | 0.0014273 | 0.00209498 | 7.519190E-04 | 3.189230E-04 |
| x^4 y^0 | -4.977900E-04 | -0.00126439 | -3.511720E-05 | -1.615050E-05 |
| x^2 y^2 | -2.887420E-04 | 0.00292526 | -6.960540E-05 | 1.528240E-05 |
| x^0 y^4 | -5.490590E-05 | 8.298730E-04 | 1.533640E-04 | 7.769280E-05 |
| x^4 y^1 | -2.732130E-05 | 4.729810E-04 | -1.021680E-05 | 3.538050E-06 |
| x^2 y^3 | -1.760550E-04 | 7.206840E-04 | 9.992170E-05 | 3.143940E-05 |
| x^0 y^5 | -1.012250E-05 | -8.695470E-05 |  | 4.056550E-06 |
| x^6 y^0 | 2.205830E-05 | 3.072780E-06 | 5.481570E-06 | 1.330380E-06 |
| x^4 y^2 | -2.508260E-05 | 9.962680E-05 | -1.621640E-05 | -6.830230E-06 |
| x^2 y^4 | 4.887630E-05 | 9.374470E-05 | 1.006030E-05 | 2.861890E-06 |
| x^0 y^6 | 6.497160E-06 | -3.567050E-05 | -2.970820E-06 | 5.042970E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -20 | 0 | 0 | decenter first |
| 5 | 0 | -1.84477 | -41 | 0 | 0 | decenter first |
| 7 | 0 | 5.0139529 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 2.1479874 | 41 | 0 | 0 | decenter first |
| 11 | 0 | -2.2231309 | 20 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 31.6) and (0, -31.6) | 1.88 | mm | 0.094 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (24.8, 0) | 1.41 | mm | 0.07 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.010 to 0.034 mm (rms diameter).
- The patent prints C60 of surface 6 as 3.07278e06. A minus sign is missing in the exponent: it is
  taken as 3.07278e-06.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
