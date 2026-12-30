# Laser scanner with a freeform prism, 54 degrees

- lens: US6795223B2/example-2
- source: US6795223B2
- example: Example 2, in text.md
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
| 1 | XY polynomial | infinity | 4.98 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.5375518 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.688977 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.8274936 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.8842701 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -3.5312338 | 1.5254 / 56.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.7565368 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.9364599 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.01283 | -0.0012602 | -0.019853 | -0.0012602 | -0.0012602 | 0.035143 | -0.47149 |
| x^0 y^2 | -0.10765 | 0.006587 | 0.012833 | 0.006587 | 0.006587 | 0.029244 | -0.18302 |
| x^2 y^1 | -0.0068597 | 8.653900E-04 | -5.284800E-04 | 8.653900E-04 | 8.653900E-04 | -0.010733 | -0.15918 |
| x^0 y^3 | -0.0073302 | -0.0014889 | 3.736600E-04 | -0.0014889 | -0.0014889 | -0.0046492 | -0.010259 |
| x^4 y^0 | 6.878400E-05 | 9.768100E-05 | 2.243400E-04 | 9.768100E-05 | 9.768100E-05 | -0.0037851 | 0.18967 |
| x^2 y^2 | 0.0020958 | 6.786300E-04 | 6.485600E-04 | 6.786300E-04 | 6.786300E-04 | -0.0044587 | 0.27011 |
| x^0 y^4 | 0.0042746 | 2.635100E-05 | 1.960900E-06 | 2.635100E-05 | 2.635100E-05 | -0.0011223 | 0.023839 |
| x^4 y^1 | -1.405600E-05 | -7.922700E-06 | 2.170800E-05 | -7.922700E-06 | -7.922700E-06 | -0.001516 |  |
| x^2 y^3 | 2.187800E-04 | 1.288100E-04 | -3.021300E-04 | 1.288100E-04 | 1.288100E-04 | -0.0012923 |  |
| x^0 y^5 | -5.613000E-04 | 4.132700E-05 | -1.666000E-05 | 4.132700E-05 | 4.132700E-05 | -3.024800E-04 |  |
| x^6 y^0 | 1.233500E-06 | -1.335200E-06 | -3.279800E-05 | -1.335200E-06 | -1.335200E-06 | -4.568000E-04 |  |
| x^4 y^2 | -8.317500E-06 | -2.833100E-06 | -2.448100E-06 | -2.833100E-06 | -2.833100E-06 | -1.257900E-04 |  |
| x^2 y^4 | -7.081900E-05 | 1.219900E-05 | 4.373100E-05 | 1.219900E-05 | 1.219900E-05 | -1.763100E-04 |  |
| x^0 y^6 | 3.582400E-05 | 5.797100E-06 | -3.473600E-06 | 5.797100E-06 | 5.797100E-06 | -3.756700E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.41 | 46.6 | 0 | 0 | decenter first |
| 4 | 0 | -0.9901148 | 27.31 | 0 | 0 | decenter first |
| 6 | 0 | 2.502799 | -27.31 | 0 | 0 | decenter first |
| 8 | 0 | -0.8473294 | 4.17 | 0 | 0 | decenter first |
| 10 | 0 | 0.7121982 | -4.17 | 0 | 0 | decenter first |
| 12 | 0 | -1.2163008 | 19.29 | 0 | 0 | decenter first |
| 14 | 0 | -3.3009631 | 13.81 | 0 | 0 | decenter first |
| 16 | 0 | 0.0635835 | 18.67 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.0008 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field of 54 degrees wide and 42 degrees high comes from tilting the mirror. The table has
  the mirror in its middle position, where only the middle of the screen is seen. So the field
  here is only (0, 0).
- The text gives no size of the mirror for this example. 1 mm is used, as in the examples 1 and 3.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
