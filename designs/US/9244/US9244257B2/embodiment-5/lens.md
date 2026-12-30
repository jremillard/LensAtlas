# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9244257B2/embodiment-5
- source: US9244257B2
- example: Fifth embodiment, in text.md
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
- Fields, object height in mm as (x, y): (0, 5.91), (7.2576, 5.91), (0, 10.446), (0, 1.374),
  (7.2576, 10.446), (7.2576, 1.374).
- Image: surface 36, plane.

| position | screen diagonal (inch) | d19 | d23 | d27 | d29 | d35 |
|---|---|---|---|---|---|---|
| 1 | 48 | 6.73 | 10.96 | 13.53 | 49.15 | 238.93 |
| 2 | 60 | 7.29 | 10.87 | 11.36 | 50.85 | 291.49 |
| 3 | 80 | 7.76 | 10.77 | 9.3 | 52.54 | 378.24 |

The positions are the three screen sizes of the patent. The columns are the distances d19 (DA in the
patent), d23 (DB in the patent), d27 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.5168 / 64.1983 | surface 2 in the patent |
| 2 | sphere | infinity | 29 | air | surface 3 in the patent |
| 3 | even asphere | 12.975 | 5.28 | 1.48749 / 70.2363 | surface 4 in the patent |
| 4 | even asphere | -29.299 | 2.06 | air | surface 5 in the patent |
| 5 | sphere | -40.76 | 0.8 | 1.86879 / 26.3428 | surface 6 in the patent |
| 6 | sphere | 35.62 | 3.15 | air | surface 7 in the patent |
| 7 | sphere | 21.156 | 0.8 | 1.8 / 29.8447 | surface 8 in the patent |
| 8 | sphere | 10.395 | 3.78 | 1.54814 / 45.7843 | surface 9 in the patent |
| 9 | sphere | 70.46 | 0.61 | air | surface 10 in the patent |
| 10 | sphere | infinity | 2.44 | air | stop |
| 11 | even asphere | 23.366 | 4.28 | 1.73785 / 27.4138 | surface 11 in the patent |
| 12 | even asphere | -25.543 | 0.3 | air | surface 12 in the patent |
| 13 | sphere | 40.202 | 0.8 | 1.82395 / 44.458 | surface 13 in the patent |
| 14 | sphere | 16.681 | 2.16 | air | surface 14 in the patent |
| 15 | sphere | 1262.987 | 4.79 | 1.48749 / 70.4412 | surface 15 in the patent |
| 16 | sphere | -12.216 | 1 | 1.8147 / 35.8667 | surface 16 in the patent |
| 17 | sphere | 56.709 | 5.65 | air | surface 17 in the patent |
| 18 | sphere | -227.979 | 4.76 | 1.58723 / 39.4156 | surface 18 in the patent |
| 19 | sphere | -25.861 | d19 | air | surface 19 in the patent |
| 20 | sphere | 130.721 | 5.28 | 1.51633 / 64.142 | surface 20 in the patent |
| 21 | sphere | -70.396 | 6.54 | air | surface 21 in the patent |
| 22 | sphere | 49.348 | 5.45 | 1.58108 / 33.9747 | surface 22 in the patent |
| 23 | sphere | 320.489 | d23 | air | surface 23 in the patent |
| 24 | sphere | -30.134 | 1.5 | 1.87464 / 34.8483 | surface 24 in the patent |
| 25 | sphere | -122.918 | 3.34 | air | surface 25 in the patent |
| 26 | even asphere | -34.455 | 1.2 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | 55.5 | d27 | air | surface 27 in the patent |
| 28 | even asphere | -64.791 | 5.28 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -43.625 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -69.19 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.104 | -4.28E-05 | -1.14E-07 | -3.46E-10 | -4.96E-12 | 0 | 0 | 0 |
| 4 | 0 | 5.33E-05 | -9.59E-08 | 5.24E-10 | 0 | 0 | 0 | 0 |
| 11 | -2.726 | 9.83E-06 | -7.46E-08 | -1.86E-10 | 0 | 0 | 0 | 0 |
| 12 | 2.405 | 3.56E-05 | -6.52E-08 | 0 | 0 | 0 | 0 | 0 |
| 26 | -3.952 | 5.57E-06 | 9.91E-09 | -3.86E-11 | 2.41E-14 | 0 | 0 | 0 |
| 27 | -64.787 | -2.31E-05 | 3.16E-08 | -4.62E-11 | 3.52E-14 | -1.81E-17 | 0 | 0 |
| 28 | 1.978 | -6.12E-05 | 1.27E-07 | -9.95E-11 | 3.2E-14 | -6.81E-18 | 0 | 0 |
| 29 | -0.469 | -3.8E-05 | 4.35E-08 | -1.5E-11 | 5.58E-14 | -1.12E-16 | 7.35E-20 | -1.8E-23 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.1200E-02 |
| x^0 y^2 | 2.3400E-03 |
| x^2 y^1 | 7.4000E-05 |
| x^0 y^3 | -2.5300E-04 |
| x^4 y^0 | -9.3600E-07 |
| x^2 y^2 | 6.0100E-06 |
| x^0 y^4 | -2.4500E-06 |
| x^4 y^1 | -5.5500E-08 |
| x^2 y^3 | 1.6000E-07 |
| x^0 y^5 | 2.1000E-08 |
| x^6 y^0 | 2.1400E-10 |
| x^4 y^2 | -3.2200E-09 |
| x^2 y^4 | 8.5300E-10 |
| x^0 y^6 | 5.8700E-10 |
| x^6 y^1 | 5.8200E-12 |
| x^4 y^3 | -9.2300E-11 |
| x^2 y^5 | -2.1900E-11 |
| x^0 y^7 | 8.1700E-13 |
| x^8 y^0 | -2.6200E-14 |
| x^6 y^2 | 3.0600E-13 |
| x^4 y^4 | -9.5200E-13 |
| x^2 y^6 | -1.0100E-13 |
| x^0 y^8 | -4.0900E-14 |
| x^8 y^1 | 2.1900E-16 |
| x^6 y^3 | 8.7600E-15 |
| x^4 y^5 | 7.0800E-16 |
| x^2 y^7 | 4.1700E-15 |
| x^0 y^9 | -4.8400E-17 |
| x^10 y^0 | 2.4200E-18 |
| x^8 y^2 | 1.1000E-17 |
| x^6 y^4 | 7.9100E-17 |
| x^4 y^6 | 4.9300E-17 |
| x^2 y^8 | 3.7200E-17 |
| x^0 y^10 | 2.1600E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 13.3 | 8.88 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -8.88 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.91) of the display | position 1 | 1033.9 | mm | 10.3 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.91) of the display | position 2 | 1292.3 | mm | 12.9 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.91) of the display | position 3 | 1723.1 | mm | 17.2 | printed | screen of 80 inches, with the shape of the display |
| y_f | 12.720 (distance of the farthest corner of the display from the axis, in mm) divided by the focal length of the lens part, surfaces 3 to 29 | position 3 | 0.736 |  | 0.002 | printed | Table 26, Expression 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- The aspheric terms are printed with three or four digits. That explains the blur at the upper
  corners.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 0.1 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 36 um at the middle, the sides and the corners; with 0.12 it is at most 20 um in
  the middle and at the middle of the sides. The outermost rays of the full cone go astray at the
  upper corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
