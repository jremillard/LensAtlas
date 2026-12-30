# Laser scanner with a freeform prism, 54 degrees

- lens: US6795223B2/example-3
- source: US6795223B2
- example: Example 3, in text.md
- type: laser scanning lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A scanner that paints a picture with a light point. The light of a laser diode goes through a
small plastic prism with free curved faces, is thrown to a tiny moving mirror, comes back into the
same prism and leaves it for the screen. The table runs backwards, from the screen to the laser
diode. By Olympus, from the patent "Scanning optical system".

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

- Object at a distance of 1000 from surface 1.
- Stop: surface 9, diameter 1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 5 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.4793107 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.5101817 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.3783521 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.7218069 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -3.5289044 | 1.5254 / 56.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.8768081 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.9746323 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0020048 | 0.0093276 | -0.011936 | 0.0093276 | 0.0093276 | 0.021168 | -0.76734 |
| x^0 y^2 | -0.065253 | 0.012305 | 0.015613 | 0.012305 | 0.012305 | 0.031444 | -0.24281 |
| x^2 y^1 | -0.0021891 | 0.0033701 | 9.837100E-04 | 0.0033701 | 0.0033701 | -0.012773 | 0.01037 |
| x^0 y^3 | -0.052349 | 6.206700E-04 | -3.243300E-04 | 6.206700E-04 | 6.206700E-04 | -0.004925 | -0.039036 |
| x^4 y^0 | 4.338500E-04 | -2.619400E-04 | -5.015400E-04 | -2.619400E-04 | -2.619400E-04 | 1.877200E-04 | 0.50781 |
| x^2 y^2 | 0.0025336 | 5.508400E-04 | 0.0031318 | 5.508400E-04 | 5.508400E-04 | -9.223300E-04 | 0.35355 |
| x^0 y^4 | 0.0082781 | -1.780700E-04 | -6.515700E-06 | -1.780700E-04 | -1.780700E-04 | -0.0012437 | 0.050029 |
| x^4 y^1 | -2.311200E-05 | -9.268800E-05 | -2.889300E-04 | -9.268800E-05 | -9.268800E-05 | 0.025286 |  |
| x^2 y^3 | -4.816100E-04 | 2.385100E-04 | -0.0011561 | 2.385100E-04 | 2.385100E-04 | 0.0045186 |  |
| x^0 y^5 | 0.0036053 | -6.196000E-05 | 3.220900E-05 | -6.196000E-05 | -6.196000E-05 | -3.034200E-04 |  |
| x^6 y^0 | -5.044300E-06 | 1.148200E-07 | 3.973900E-05 | 1.148200E-07 | 1.148200E-07 | 0.016796 |  |
| x^4 y^2 | -1.002400E-05 | -7.782700E-06 | 7.092000E-05 | -7.782700E-06 | -7.782700E-06 | 0.01345 |  |
| x^2 y^4 | 4.941000E-05 | 4.187100E-05 | 1.281200E-04 | 4.187100E-05 | 4.187100E-05 | 0.0016931 |  |
| x^0 y^6 | -8.478400E-04 | 8.936300E-06 | -3.353200E-06 | 8.936300E-06 | 8.936300E-06 | -2.731600E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.5 | 44.98 | 0 | 0 | decenter first |
| 4 | 0 | -0.988735 | 30.19 | 0 | 0 | decenter first |
| 6 | 0 | 2.6042634 | -30.19 | 0 | 0 | decenter first |
| 8 | 0 | -1.4500501 | 15.84 | 0 | 0 | decenter first |
| 10 | 0 | 1.0187645 | -15.84 | 0 | 0 | decenter first |
| 12 | 0 | -1.2644894 | 22.97 | 0 | 0 | decenter first |
| 14 | 0 | -2.903178 | 16.03 | 0 | 0 | decenter first |
| 16 | 0 | 0.0882716 | 14.78 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.0032 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field of 54 degrees wide and 42 degrees high comes from tilting the mirror. The table has
  the mirror in its middle position, where only the middle of the screen is seen. So the field
  here is only (0, 0).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
