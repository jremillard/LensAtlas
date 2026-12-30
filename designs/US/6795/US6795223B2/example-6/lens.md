# Laser scanner with a freeform prism, 82 degrees

- lens: US6795223B2/example-6
- source: US6795223B2
- example: Example 6, in text.md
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

- Object at a distance of 10 from surface 1.
- Stop: surface 9, diameter 2.6.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 4.13 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -2.4479585 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.4241089 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.813362 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.8166927 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -2.0728912 | 1.5254 / 56.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 2.7374374 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.8143669 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.014579 | 0.01396 | 0.0093942 | 0.01396 | 0.01396 | 0.046653 | -0.33176 |
| x^0 y^2 | -0.10257 | 0.012346 | 0.017229 | 0.012346 | 0.012346 | 0.034104 | -0.14184 |
| x^2 y^1 | -9.204000E-04 | 0.0024723 | 0.002397 | 0.0024723 | 0.0024723 | -0.016228 | 0.24167 |
| x^0 y^3 | -0.010489 | 1.014700E-04 | 3.579000E-05 | 1.014700E-04 | 1.014700E-04 | -0.0075431 | 0.12728 |
| x^4 y^0 | -9.903500E-05 | -1.617600E-04 | 2.999900E-04 | -1.617600E-04 | -1.617600E-04 | -0.0030449 | 0.088749 |
| x^2 y^2 | 0.0059168 | 8.188600E-04 | 3.811800E-05 | 8.188600E-04 | 8.188600E-04 | -0.0018865 | -0.10491 |
| x^0 y^4 | 0.0048469 | 2.094700E-05 | -1.641000E-04 | 2.094700E-05 | 2.094700E-05 | 7.548500E-04 | -0.067796 |
| x^4 y^1 | -8.751400E-06 | -1.797700E-04 | -1.315200E-04 | -1.797700E-04 | -1.797700E-04 | 0.0015596 |  |
| x^2 y^3 | 0.0012191 | 4.111700E-05 | -1.693700E-05 | 4.111700E-05 | 4.111700E-05 | 0.0013141 |  |
| x^0 y^5 | -9.979400E-04 | -1.170000E-04 | -5.356000E-06 | -1.170000E-04 | -1.170000E-04 | 4.065200E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.62 | 47.9 | 0 | 0 | decenter first |
| 4 | 0 | -2.4108918 | 20.95 | 0 | 0 | decenter first |
| 6 | 0 | 3.1267897 | -20.95 | 0 | 0 | decenter first |
| 8 | 0 | -1.2746051 | 0.15 | 0 | 0 | decenter first |
| 10 | 0 | 1.2698534 | -0.15 | 0 | 0 | decenter first |
| 12 | 0 | -1.4289934 | 17.53 | 0 | 0 | decenter first |
| 14 | 0 | -1.6364097 | -3.66 | 0 | 0 | decenter first |
| 16 | 0 | -0.7663593 | 35.78 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.4064 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field of 82 degrees wide, one line only comes from tilting the mirror. The table has the
  mirror in its middle position, where only the middle of the screen is seen. So the field here is
  only (0, 0).
- The table prints 10 mm for the distance of the screen, not 1000 mm as in the other examples.
  With other distances the light point gets worse.
- The light point is not good at the full width of the mirror of 2.6 mm: 4 of the rays at the edge
  miss the diode side of the prism. Up to about 1.3 mm it is sharp. No misprint could be found
  that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
