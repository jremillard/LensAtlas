# Laser scanner with a freeform prism, with a diffractive surface

- lens: US6795223B2/example-5
- source: US6795223B2
- example: Example 5, in text.md
- type: laser scanning lens, folded
- elements: 3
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
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 4.92 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.8263212 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 3.196371 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.4929841 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -1.4888857 | mirror | stop, scanning mirror, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -3.8367139 | 1.5254 / 56.3 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.7384902 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.31988 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0.007541 | 1001 / -3.45 | diffractive surface, as a thin layer of very high index, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.4529875 | 1.5254 / 56.3 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.1981272 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.002711 | -0.0063232 | -0.016315 | -0.0063232 | -0.0063232 | 0.029891 | -0.68396 | 1.055900E-04 |
| x^0 y^2 | -0.041822 | 0.0060261 | 0.012307 | 0.0060261 | 0.0060261 | 0.030951 | -0.20892 | 3.951300E-05 |
| x^2 y^1 | -0.0083156 | -3.291500E-04 | -0.0018756 | -3.291500E-04 | -3.291500E-04 | -0.0093571 | -0.17517 | 1.884700E-04 |
| x^0 y^3 | -0.026287 | -0.0044498 | 6.297000E-04 | -0.0044498 | -0.0044498 | -0.0052875 | -0.012761 | 1.678500E-04 |
| x^4 y^0 | -8.151200E-06 | -1.709000E-05 | 9.537900E-05 | -1.709000E-05 | -1.709000E-05 | -0.0051673 | 0.45728 | -2.875000E-04 |
| x^2 y^2 | 0.0041432 | 0.0017254 | 0.0013103 | 0.0017254 | 0.0017254 | -5.131700E-04 | 0.55687 | -0.0046702 |
| x^0 y^4 | -6.574700E-04 | 7.904700E-04 | -1.196700E-04 | 7.904700E-04 | 7.904700E-04 | -0.0011087 | 0.033352 | 3.190200E-05 |
| x^4 y^1 | 2.900800E-06 | -1.579100E-04 | -2.887600E-05 | -1.579100E-04 | -1.579100E-04 | 0.0026635 |  | 0.0044625 |
| x^2 y^3 | 1.912500E-04 | 3.866800E-04 | -8.646700E-04 | 3.866800E-04 | 3.866800E-04 | 0.001863 |  | 0.020071 |
| x^0 y^5 | 2.687600E-04 | 6.028200E-05 | -5.185700E-05 | 6.028200E-05 | 6.028200E-05 | -2.682900E-04 |  | -4.699500E-05 |
| x^6 y^0 | -8.909700E-06 | -1.816200E-05 | -8.125200E-05 | -1.816200E-05 | -1.816200E-05 | 0.0034886 |  |  |
| x^4 y^2 | -7.001800E-05 | -3.443100E-05 | 1.213100E-04 | -3.443100E-05 | -3.443100E-05 | 0.0018096 |  |  |
| x^2 y^4 | 2.523400E-06 | 5.173000E-05 | 1.325800E-04 | 5.173000E-05 | 5.173000E-05 | 8.259800E-04 |  |  |
| x^0 y^6 | -3.287200E-05 | 9.206000E-07 | 6.382000E-06 | 9.206000E-07 | 9.206000E-07 | -2.477000E-05 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.84 | 50.44 | 0 | 0 | decenter first |
| 4 | 0 | -0.7692636 | 23.65 | 0 | 0 | decenter first |
| 6 | 0 | 2.2395787 | -23.65 | 0 | 0 | decenter first |
| 8 | 0 | -0.0140871 | -3.74 | 0 | 0 | decenter first |
| 10 | 0 | 0.1114429 | 3.74 | 0 | 0 | decenter first |
| 12 | 0 | -1.0330665 | 15.63 | 0 | 0 | decenter first |
| 14 | 0 | -3.3499867 | 15.25 | 0 | 0 | decenter first |
| 16 | 0 | 0.1737147 | 18.6798651 | 0 | 0 | decenter first |
| 18 | 0 | 0.0724095 | 0.0001349 | 0 | 0 | decenter first |
| 20 | 0 | -0.0927486 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0.0857065 | 1.17 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.0081 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field comes from tilting the mirror. The text prints no angle for this example. The table
  has the mirror in its middle position, where only the middle of the screen is seen. So the field
  here is only (0, 0).
- The text gives no size of the mirror for this example. 1 mm is used, as in the examples 1 and 3.
- The diffractive surface is a thin layer with the index 1001, as in the patent (Sweatt model).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
