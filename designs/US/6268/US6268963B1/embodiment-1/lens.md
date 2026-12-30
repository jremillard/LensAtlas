# Folded camera lens with 4 freeform mirrors and crossing light, 52.6 x 40.6 degrees

- lens: US6268963B1/embodiment-1
- source: US6268963B1
- example: numerical value embodiment 1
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
- Stop: surface 1, diameter 1.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0), (20.3, 26.3),
  (20.3, -26.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.2 | air | stop, surface 1 in the patent |
| 2 | sphere | -12.5 | 5.13 | 1.48911 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -4.2632221 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 11.0865544 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -4.2109596 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 4.6193977 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 7.045 | 1.1 | air | surface 7 in the patent |
| 13 | sphere | infinity | 4 | 1.51386 / 64.15 | surface 8 in the patent |
| 14 | sphere | infinity | 1 | air | surface 9 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| a | -2.77493 | -8.64277 | -4.38725 | 26.0391 |
| b | 5.58952 | 4.47924 | 7.21568 | 15.4778 |
| t (deg) | 11.607 | 27.8791 | -1.02898 | -32.1335 |
| x^2 y^1 | 0.00127961 | -0.00173032 | 0.00115941 | 6.619580E-04 |
| x^0 y^3 | 0.00114079 | -0.00104373 | 6.388840E-04 | 3.592430E-04 |
| x^4 y^0 | -2.157200E-04 | 3.721970E-04 | 4.133420E-04 | 3.290490E-04 |
| x^2 y^2 | -5.169870E-04 | -0.00108129 | 8.230490E-04 | 7.811300E-04 |
| x^0 y^4 | -4.290510E-05 | 1.155400E-04 | 3.767810E-04 | 3.743700E-04 |
| x^4 y^1 | -2.030110E-04 | -2.977200E-04 | 5.512060E-05 | 2.336520E-05 |
| x^2 y^3 | 1.383710E-06 | 2.128930E-04 | 4.138080E-05 | -6.372400E-06 |
| x^0 y^5 | -2.564670E-05 | -6.277000E-05 | 4.689760E-05 | 1.653770E-05 |
| x^6 y^0 | 5.932220E-06 | 1.902050E-05 | -4.047690E-05 | -1.155320E-05 |
| x^4 y^2 | -3.146370E-06 | -7.551430E-05 | -1.501100E-04 | -4.086640E-05 |
| x^2 y^4 | 1.682250E-05 | 1.410500E-04 | -6.344220E-05 | -2.169280E-05 |
| x^0 y^6 | -1.977010E-05 | -7.197420E-05 | -3.222590E-05 | -1.062580E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -1.7735381 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 4.5922012 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 1.7518902 | 45 | 0 | 0 | decenter first |
| 11 | 0 | -1.9134172 | 22.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 26.3) and (0, -26.3) | 1.88 | mm | 0.094 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (20.3, 0) | 1.41 | mm | 0.07 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.025 to 0.055 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
