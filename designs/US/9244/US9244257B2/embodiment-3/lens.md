# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9244257B2/embodiment-3
- source: US9244257B2
- example: Third embodiment, in text.md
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
- Fields, object height in mm as (x, y): (0, 5.62), (6.912, 5.62), (0, 9.94), (0, 1.3), (6.912,
  9.94), (6.912, 1.3).
- Image: surface 36, plane.

| position | screen diagonal (inch) | d19 | d21 | d25 | d29 | d35 |
|---|---|---|---|---|---|---|
| 1 | 48 | 6.5 | 8.94 | 13.64 | 40.57 | 239.78 |
| 2 | 60 | 7.57 | 8.47 | 12.01 | 41.6 | 291.71 |
| 3 | 80 | 8.5 | 8.05 | 10.26 | 42.83 | 378.38 |

The positions are the three screen sizes of the patent. The columns are the distances d19 (DA in the
patent), d21 (DB in the patent), d25 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.5168 / 64.1983 | surface 2 in the patent |
| 2 | sphere | infinity | 28 | air | surface 3 in the patent |
| 3 | even asphere | 19.765 | 3.36 | 1.48749 / 70.2363 | surface 4 in the patent |
| 4 | even asphere | -67.954 | 4.5 | air | surface 5 in the patent |
| 5 | sphere | 24.431 | 1 | 1.90366 / 31.315 | surface 6 in the patent |
| 6 | sphere | 15.956 | 4.58 | air | surface 7 in the patent |
| 7 | sphere | 29.43 | 0.75 | 1.90366 / 31.315 | surface 8 in the patent |
| 8 | sphere | 12.701 | 6.46 | 1.58144 / 40.7476 | surface 9 in the patent |
| 9 | sphere | -20.585 | 0.3 | air | surface 10 in the patent |
| 10 | sphere | infinity | 0.3 | air | stop |
| 11 | even asphere | 25.032 | 4.42 | 1.48749 / 70.4412 | surface 11 in the patent |
| 12 | even asphere | -18.832 | 0.3 | air | surface 12 in the patent |
| 13 | sphere | -75.099 | 1.01 | 1.83481 / 42.7253 | surface 13 in the patent |
| 14 | sphere | 15.401 | 3.65 | air | surface 14 in the patent |
| 15 | sphere | -35.558 | 3.52 | 1.48749 / 70.2363 | surface 15 in the patent |
| 16 | sphere | -12.066 | 1.2 | 1.90366 / 31.315 | surface 16 in the patent |
| 17 | sphere | -24.959 | 9.14 | air | surface 17 in the patent |
| 18 | sphere | 98.434 | 5.26 | 1.7847 / 26.2912 | surface 18 in the patent |
| 19 | sphere | -44.523 | d19 | air | surface 19 in the patent |
| 20 | sphere | 41.644 | 3.57 | 1.69895 / 30.1279 | surface 20 in the patent |
| 21 | sphere | 138.666 | d21 | air | surface 21 in the patent |
| 22 | sphere | -27.076 | 1.2 | 1.84666 / 23.7779 | surface 22 in the patent |
| 23 | sphere | -112.416 | 4.89 | air | surface 23 in the patent |
| 24 | even asphere | -24.847 | 3.73 | 1.53046 / 55.8 | surface 24 in the patent |
| 25 | even asphere | 67.396 | d25 | air | surface 25 in the patent |
| 26 | even asphere | -21.98 | 4.36 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | -26.619 | 0.3 | air | surface 27 in the patent |
| 28 | even asphere | -53.067 | 4 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -30.336 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -79.13 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.321 | -1.549E-05 | 2.348E-07 | -8.023E-10 | 2.681E-11 | 0 | 0 | 0 |
| 4 | 0 | 6.621E-05 | 2.759E-07 | -1.14E-11 | 2.885E-11 | 0 | 0 | 0 |
| 11 | 0.039 | 1.376E-06 | -4.475E-08 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0.189 | 2.53E-06 | -6.381E-08 | 0 | 0 | 0 | 0 | 0 |
| 24 | -0.727 | 1.733E-05 | -1.008E-07 | 3.294E-10 | -5.241E-13 | 0 | 0 | 0 |
| 25 | -3.607 | -4.578E-05 | 7.716E-08 | -1.653E-10 | 2.335E-13 | -1.953E-16 | 0 | 0 |
| 26 | -0.801 | 2.66E-05 | -3.323E-07 | 1.159E-09 | -1.614E-12 | 8.043E-16 | 0 | 0 |
| 27 | -0.439 | 1.047E-05 | 7.131E-08 | -1.254E-09 | 3.952E-12 | -4.868E-15 | 2.111E-18 | 0 |
| 28 | 2.299 | -7.581E-05 | 5.903E-07 | -3.35E-09 | 9.671E-12 | -1.452E-14 | 1.119E-17 | -3.585E-21 |
| 29 | -1.174 | -5.71E-05 | 2.478E-07 | -1.176E-09 | 3.283E-12 | -4.59E-15 | 3.119E-18 | -8.254E-22 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.2663E-02 |
| x^0 y^2 | 9.0693E-03 |
| x^2 y^1 | -1.4730E-05 |
| x^0 y^3 | -1.5861E-04 |
| x^4 y^0 | -1.6146E-06 |
| x^2 y^2 | 1.7056E-06 |
| x^0 y^4 | -1.9417E-06 |
| x^4 y^1 | -1.8278E-08 |
| x^2 y^3 | 1.2447E-07 |
| x^0 y^5 | 1.7523E-08 |
| x^6 y^0 | 6.1211E-10 |
| x^4 y^2 | -6.9304E-10 |
| x^2 y^4 | 1.4859E-09 |
| x^0 y^6 | 4.8433E-10 |
| x^6 y^1 | 7.2389E-12 |
| x^4 y^3 | -3.8764E-11 |
| x^2 y^5 | -1.6595E-11 |
| x^0 y^7 | -3.3449E-13 |
| x^8 y^0 | -1.3657E-13 |
| x^6 y^2 | 1.4026E-13 |
| x^4 y^4 | -2.9312E-13 |
| x^2 y^6 | -2.3637E-13 |
| x^0 y^8 | -3.9507E-14 |
| x^8 y^1 | -6.9844E-16 |
| x^6 y^3 | 7.0885E-15 |
| x^4 y^5 | 6.9612E-15 |
| x^2 y^7 | 2.4919E-15 |
| x^0 y^9 | 6.5428E-17 |
| x^10 y^0 | 1.4330E-17 |
| x^8 y^2 | 1.3597E-17 |
| x^6 y^4 | 8.4166E-17 |
| x^4 y^6 | 8.6819E-17 |
| x^2 y^8 | 3.5818E-17 |
| x^0 y^10 | 3.2204E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 8.23 | 9.28 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -9.28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.62) of the display | position 1 | 1033.9 | mm | 10.3 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.62) of the display | position 2 | 1292.3 | mm | 12.9 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.62) of the display | position 3 | 1723.1 | mm | 17.2 | printed | screen of 80 inches, with the shape of the display |
| y_f | 12.107 (distance of the farthest corner of the display from the axis, in mm) divided by the focal length of the lens part, surfaces 3 to 29 | position 3 | 0.560 |  | 0.002 | printed | Table 26, Expression 7 |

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
  within 0.2 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 44 um at the middle, the sides and the corners; with 0.12 it is at most 28 um in
  the middle and at the middle of the sides. The outermost rays of the full cone go astray at the
  upper corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
