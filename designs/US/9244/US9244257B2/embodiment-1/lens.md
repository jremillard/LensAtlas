# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9244257B2/embodiment-1
- source: US9244257B2
- example: First embodiment, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a projector that stands very close to the wall, by Ricoh, from the patent
"Projection optical system and projector apparatus". It has 14 lens elements. A flat mirror behind
them folds the light, and a concave freeform mirror throws it on the screen. Three screen sizes are
given, from 48 to 80 inches.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the z axis of the surface. After a mirror the
  axes do not turn around. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = sum of the coefficients times x^m y^n. There is no base sphere, so the radius
  is infinity and K is 0. The patent calls them C_j with j = ((m+n)² + m + 3n)/2 + 1.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 1 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.195.
- Fields, object height in mm as (x, y): (0, 5.63), (6.912, 5.63), (0, 9.95), (0, 1.31), (6.912,
  9.95), (6.912, 1.31).
- Image: surface 36, plane.

| position | screen diagonal (inch) | d19 | d21 | d25 | d29 | d35 |
|---|---|---|---|---|---|---|
| 1 | 48 | 8.19 | 10.24 | 9.34 | 43.42 | 240.88 |
| 2 | 60 | 8.53 | 10.04 | 7.37 | 45.26 | 292.74 |
| 3 | 80 | 8.47 | 10.01 | 4.86 | 47.86 | 378.87 |

The positions are the three screen sizes of the patent. The columns are the distances d19 (DA in the
patent), d21 (DB in the patent), d25 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.5168 / 64.2 | surface 2 in the patent |
| 2 | sphere | infinity | 28 | air | surface 3 in the patent |
| 3 | even asphere | 14.232 | 5.85 | 1.48749 / 70.4412 | surface 4 in the patent |
| 4 | even asphere | -82.606 | 1.03 | air | surface 5 in the patent |
| 5 | sphere | 28.36 | 1 | 1.84666 / 23.7779 | surface 6 in the patent |
| 6 | sphere | 17.723 | 9.48 | air | surface 7 in the patent |
| 7 | sphere | 54.064 | 4.83 | 1.54814 / 45.7843 | surface 8 in the patent |
| 8 | sphere | -9.762 | 0.8 | 1.90366 / 31.315 | surface 9 in the patent |
| 9 | sphere | -15.549 | 0.1 | air | surface 10 in the patent |
| 10 | sphere | infinity | 0.3 | air | stop |
| 11 | sphere | 102.973 | 2.68 | 1.48749 / 70.4412 | surface 11 in the patent |
| 12 | sphere | -16.673 | 0.1 | air | surface 12 in the patent |
| 13 | sphere | -29.387 | 3.99 | 1.83481 / 42.7218 | surface 13 in the patent |
| 14 | sphere | 23.734 | 3.83 | air | surface 14 in the patent |
| 15 | sphere | -34.163 | 5.47 | 1.53172 / 48.8407 | surface 15 in the patent |
| 16 | sphere | -9.107 | 0.9 | 1.804 / 46.5834 | surface 16 in the patent |
| 17 | sphere | -21.305 | 3.69 | air | surface 17 in the patent |
| 18 | sphere | 72.991 | 5.05 | 1.6398 / 34.4664 | surface 18 in the patent |
| 19 | sphere | -32.929 | d19 | air | surface 19 in the patent |
| 20 | sphere | 41.387 | 2.83 | 1.69895 / 30.1279 | surface 20 in the patent |
| 21 | sphere | 111.113 | d21 | air | surface 21 in the patent |
| 22 | sphere | -20.391 | 1 | 1.90366 / 31.315 | surface 22 in the patent |
| 23 | sphere | -154.612 | 3.04 | air | surface 23 in the patent |
| 24 | even asphere | -47.793 | 2.76 | 1.53046 / 55.8 | surface 24 in the patent |
| 25 | even asphere | 64.889 | d25 | air | surface 25 in the patent |
| 26 | even asphere | -75.133 | 2.19 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | 118.861 | 2.18 | air | surface 27 in the patent |
| 28 | even asphere | 95.608 | 5.47 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -48.685 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -68.57 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.6086 | -2.0495E-07 | 2.6808E-07 | -8.9454E-10 | 2.4766E-11 | 0 |
| 4 | 0 | 7.724E-05 | 9.9601E-08 | 2.4227E-09 | 1.1E-11 | 0 |
| 24 | 2.5635 | 2.1612E-05 | -8.0809E-09 | -2.3562E-12 | 2.4255E-14 | 0 |
| 25 | -89.5733 | -3.7358E-05 | 5.4039E-08 | -8.495E-11 | 6.3554E-14 | 0 |
| 26 | 0 | -3.0637E-05 | 5.4069E-08 | -7.1309E-11 | -1.9333E-14 | 1.6204E-16 |
| 27 | 21.8336 | -4.2214E-05 | -1.13E-08 | 7.8769E-11 | -2.3214E-13 | 2.9588E-16 |
| 28 | -99 | -7.5596E-06 | -3.4189E-08 | 6.3468E-11 | -9.6075E-14 | 0 |
| 29 | 2.4863 | -2.6426E-06 | 3.1525E-08 | -4.7602E-11 | -1.005E-14 | 0 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.2660E-02 |
| x^0 y^2 | 9.5211E-03 |
| x^2 y^1 | 1.7134E-05 |
| x^0 y^3 | -1.2972E-04 |
| x^4 y^0 | -1.3398E-06 |
| x^2 y^2 | 1.8186E-06 |
| x^0 y^4 | -2.0112E-06 |
| x^4 y^1 | -2.9636E-08 |
| x^2 y^3 | 1.0972E-07 |
| x^0 y^5 | 1.3390E-08 |
| x^6 y^0 | 5.2749E-10 |
| x^4 y^2 | -8.1285E-10 |
| x^2 y^4 | 1.5367E-09 |
| x^0 y^6 | 5.5051E-10 |
| x^6 y^1 | 1.0513E-11 |
| x^4 y^3 | -3.3882E-11 |
| x^2 y^5 | -1.4158E-11 |
| x^0 y^7 | 5.0848E-15 |
| x^8 y^0 | -1.1671E-13 |
| x^6 y^2 | 1.8650E-13 |
| x^4 y^4 | -2.4957E-13 |
| x^2 y^6 | -2.7201E-13 |
| x^0 y^8 | -5.2890E-14 |
| x^8 y^1 | -1.1336E-15 |
| x^6 y^3 | 6.6744E-15 |
| x^4 y^5 | 7.4842E-15 |
| x^2 y^7 | 2.6273E-15 |
| x^0 y^9 | 2.0300E-16 |
| x^10 y^0 | 1.2438E-17 |
| x^8 y^2 | 9.8405E-18 |
| x^6 y^4 | 8.4606E-17 |
| x^4 y^6 | 1.0066E-16 |
| x^2 y^8 | 4.5295E-17 |
| x^0 y^10 | 6.0515E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 5.4 | 5.52 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -5.52 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 1 | 1033.9 | mm | 10.3 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 2 | 1292.3 | mm | 12.9 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 3 | 1723.1 | mm | 17.2 | printed | screen of 80 inches, with the shape of the display |
| y_f | 12.115 (distance of the farthest corner of the display from the axis, in mm) divided by the focal length of the lens part, surfaces 3 to 29 | position 3 | 0.648 |  | 0.002 | printed | Table 26, Expression 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 0.2 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 2 um at the middle, the sides and the corners; with 0.12 it is at most 4 um in the
  middle and at the middle of the sides. The outermost rays of the full cone go astray at the upper
  corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
