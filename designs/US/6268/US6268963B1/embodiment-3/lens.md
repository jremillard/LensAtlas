# Folded camera lens with 4 freeform mirrors and crossing light, 52.6 x 40.6 degrees

- lens: US6268963B1/embodiment-3
- source: US6268963B1
- example: numerical value embodiment 3
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 31.7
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
- Stop: surface 1, diameter 1.34.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0), (20.3, 26.3),
  (20.3, -26.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.1 | air | stop, surface 1 in the patent |
| 2 | sphere | -16.667 | 5.13 | 1.48781 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -4.2632221 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 11.0865544 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -5.997124 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 4.6193977 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 6.389 | 1.1 | air | surface 7 in the patent |
| 13 | sphere | infinity | 4 | 1.5126 / 64.15 | surface 8 in the patent |
| 14 | sphere | infinity | 1 | air | surface 9 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| a | -33.303 | -3.73089 | -11.5368 | 4.65734 |
| b | -5.01209 | 3.72311 | -50.3463 | -7.02662 |
| t (deg) | 26.8993 | 89.7482 | -25.3006 | 5.46721 |
| x^2 y^1 | -0.00886845 | -0.0032662 | 9.501600E-04 | 0.0036499 |
| x^0 y^3 | -0.0021014 | 0.00179317 | 4.297180E-04 | 0.00165705 |
| x^4 y^0 | 4.958100E-05 | -3.071200E-04 | 3.353960E-06 | 7.974330E-06 |
| x^2 y^2 | 2.741600E-04 | 7.244530E-04 | 2.908650E-05 | -2.426600E-05 |
| x^0 y^4 | -4.853930E-06 | -7.796620E-04 | 6.213810E-05 | 3.682620E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -1.7735381 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 4.5922012 | -45 | 0 | 0 | decenter first |
| 9 | 0 | -2.4840901 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -1.9134172 | 22.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 26.3) and (0, -26.3) | 1.88 | mm | 0.094 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (20.3, 0) | 1.41 | mm | 0.07 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The angles of surfaces 5 and 6 are printed 67.50. The places of the surfaces and the law of
  reflection need 112.50 (180 - 67.50). With it the light goes from place to place and the picture
  is sharp and has the printed size. With 67.50 the light misses the next surfaces.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.018 to 0.052 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
