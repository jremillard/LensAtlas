# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9244257B2/embodiment-4
- source: US9244257B2
- example: Fourth embodiment, in text.md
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
- Fields, object height in mm as (x, y): (0, 5.64), (6.912, 5.64), (0, 9.96), (0, 1.32), (6.912,
  9.96), (6.912, 1.32).
- Image: surface 36, plane.

| position | screen diagonal (inch) | d19 | d21 | d25 | d29 | d35 |
|---|---|---|---|---|---|---|
| 1 | 48 | 5.18 | 8.77 | 15.1 | 36.91 | 269.44 |
| 2 | 60 | 6.14 | 8.38 | 13.5 | 37.94 | 328.05 |
| 3 | 80 | 6.94 | 8.04 | 11.63 | 39.36 | 425.91 |

The positions are the three screen sizes of the patent. The columns are the distances d19 (DA in the
patent), d21 (DB in the patent), d25 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.5168 / 64.1983 | surface 2 in the patent |
| 2 | sphere | infinity | 28 | air | surface 3 in the patent |
| 3 | even asphere | 18.975 | 5.24 | 1.48749 / 70.2363 | surface 4 in the patent |
| 4 | even asphere | -94.721 | 7.45 | air | surface 5 in the patent |
| 5 | sphere | 36.928 | 1.2 | 1.90366 / 31.315 | surface 6 in the patent |
| 6 | sphere | 18.89 | 3.09 | air | surface 7 in the patent |
| 7 | sphere | 24.244 | 0.8 | 1.90366 / 31.315 | surface 8 in the patent |
| 8 | sphere | 12.422 | 6.64 | 1.58144 / 40.7476 | surface 9 in the patent |
| 9 | sphere | -20.056 | 1.12 | air | surface 10 in the patent |
| 10 | sphere | infinity | 0.3 | air | stop |
| 11 | even asphere | 26.609 | 4.26 | 1.48749 / 70.4412 | surface 11 in the patent |
| 12 | even asphere | -18.832 | 0.3 | air | surface 12 in the patent |
| 13 | sphere | -48.135 | 1 | 1.83481 / 42.7253 | surface 13 in the patent |
| 14 | sphere | 18.449 | 3.42 | air | surface 14 in the patent |
| 15 | sphere | -36.328 | 3.34 | 1.48749 / 70.2363 | surface 15 in the patent |
| 16 | sphere | -12.512 | 1.2 | 1.90366 / 31.315 | surface 16 in the patent |
| 17 | sphere | -30.033 | 9.33 | air | surface 17 in the patent |
| 18 | sphere | 76.247 | 5.47 | 1.7847 / 26.2912 | surface 18 in the patent |
| 19 | sphere | -51.163 | d19 | air | surface 19 in the patent |
| 20 | sphere | 43.722 | 3.7 | 1.69895 / 30.1279 | surface 20 in the patent |
| 21 | sphere | 185.916 | d21 | air | surface 21 in the patent |
| 22 | sphere | -26.601 | 1.2 | 1.84666 / 23.7779 | surface 22 in the patent |
| 23 | sphere | -90.143 | 4.09 | air | surface 23 in the patent |
| 24 | even asphere | -29.253 | 3.38 | 1.53046 / 55.8 | surface 24 in the patent |
| 25 | even asphere | 79.813 | d25 | air | surface 25 in the patent |
| 26 | even asphere | -20.078 | 4.72 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | -27.732 | 0.3 | air | surface 27 in the patent |
| 28 | even asphere | -49.739 | 4 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -25.525 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -91.98 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.089 | -2.469E-06 | -4.814E-08 | 3.006E-09 | -1.783E-11 | 0 | 0 | 0 |
| 4 | 0 | 5.922E-05 | 4.142E-08 | 3.096E-09 | -1.936E-11 | 0 | 0 | 0 |
| 11 | -0.343 | -4.914E-07 | -8.303E-08 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0.162 | 1.163E-05 | -1.421E-07 | 0 | 0 | 0 | 0 | 0 |
| 24 | -0.358 | 5.395E-06 | -5.09E-08 | 2.247E-10 | -3.893E-13 | 0 | 0 | 0 |
| 25 | 1.571 | -4.021E-05 | 5.659E-08 | -9.41E-11 | 1.044E-13 | -9.756E-17 | 0 | 0 |
| 26 | -0.87 | 3.365E-05 | -2.766E-07 | 6.312E-10 | -3.809E-13 | -9.115E-17 | 0 | 0 |
| 27 | -0.296 | 3.583E-05 | -3.991E-07 | 1.406E-09 | -3.22E-12 | 4.465E-15 | -2.584E-18 | 0 |
| 28 | 2.278 | -3.223E-06 | -3.479E-07 | 1.305E-09 | -2.431E-12 | 3.404E-15 | -3.356E-18 | 1.496E-21 |
| 29 | -1.303 | -1.658E-05 | -7.439E-08 | -8.252E-11 | 1.311E-12 | -2.562E-15 | 1.961E-18 | -5.377E-22 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.1720E-02 |
| x^0 y^2 | 8.4731E-03 |
| x^2 y^1 | -2.3832E-05 |
| x^0 y^3 | -1.5794E-04 |
| x^4 y^0 | -1.3961E-06 |
| x^2 y^2 | 1.7240E-06 |
| x^0 y^4 | -1.9360E-06 |
| x^4 y^1 | -1.2236E-08 |
| x^2 y^3 | 1.2585E-07 |
| x^0 y^5 | 1.7568E-08 |
| x^6 y^0 | 5.2094E-10 |
| x^4 y^2 | -7.2895E-10 |
| x^2 y^4 | 1.4519E-09 |
| x^0 y^6 | 4.8374E-10 |
| x^6 y^1 | 5.3852E-12 |
| x^4 y^3 | -3.9451E-11 |
| x^2 y^5 | -1.6489E-11 |
| x^0 y^7 | -3.1742E-13 |
| x^8 y^0 | -1.1651E-13 |
| x^6 y^2 | 1.5119E-13 |
| x^4 y^4 | -2.7979E-13 |
| x^2 y^6 | -2.2888E-13 |
| x^0 y^8 | -4.0093E-14 |
| x^8 y^1 | -4.3307E-16 |
| x^6 y^3 | 7.3286E-15 |
| x^4 y^5 | 6.8302E-15 |
| x^2 y^7 | 2.3829E-15 |
| x^0 y^9 | 7.7935E-17 |
| x^10 y^0 | 1.2179E-17 |
| x^8 y^2 | 1.2304E-17 |
| x^6 y^4 | 8.0415E-17 |
| x^4 y^6 | 7.9418E-17 |
| x^2 y^8 | 3.2335E-17 |
| x^0 y^10 | 3.0703E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 8.92 | 9.97 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -9.97 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.64) of the display | position 1 | 1033.9 | mm | 10.3 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.64) of the display | position 2 | 1292.3 | mm | 12.9 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.64) of the display | position 3 | 1723.1 | mm | 17.2 | printed | screen of 80 inches, with the shape of the display |
| y_f | 12.123 (distance of the farthest corner of the display from the axis, in mm) divided by the focal length of the lens part, surfaces 3 to 29 | position 3 | 0.472 |  | 0.002 | printed | Table 26, Expression 7 |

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
  within 0.4 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 25 um at the middle, the sides and the corners; with 0.12 it is at most 19 um in
  the middle and at the middle of the sides. The outermost rays of the full cone go astray at the
  upper corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
