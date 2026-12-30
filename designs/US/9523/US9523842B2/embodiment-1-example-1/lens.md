# Ultra-short-throw projector lens, 16 lenses and a freeform mirror

- lens: US9523842B2/embodiment-1-example-1
- source: US9523842B2
- example: First embodiment, first example, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a projector that stands very close to the wall, by Ricoh, from the patent
"Projection device and projection system". It has 16 lens elements. A flat mirror behind them folds
the light, and a concave freeform mirror throws it on the screen. The glasses are chosen so that
heat does not shift the focus. Three screen sizes are given, from 48 to 80 inches.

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
- Stop: surface 12.
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 5.31), (7.2576, 5.31), (0, 9.3924), (0, 1.2276),
  (7.2576, 9.3924), (7.2576, 1.2276).
- Image: surface 40, plane.

| position | screen diagonal (inch) | d23 | d25 | d31 | d33 | d39 |
|---|---|---|---|---|---|---|
| 1 | 48 | 2 | 5.12 | 24.49 | 48.97 | 244.24 |
| 2 | 60 | 2.86 | 4.93 | 19.55 | 53.23 | 297.44 |
| 3 | 80 | 3.52 | 4.77 | 15.16 | 57.12 | 385.38 |

The positions are the three screen sizes of the patent. The columns are the distances d23 (DA in the
patent), d25 (DB in the patent), d31 (DC in the patent), d33 (DD in the patent), d39 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.51633 / 64.142 | surface 2 in the patent |
| 2 | sphere | infinity | 29 | air | surface 3 in the patent |
| 3 | even asphere | 14.54 | 4.2 | 1.53775 / 74.7031 | surface 4 in the patent |
| 4 | even asphere | -66.951 | 1.5 | air | surface 5 in the patent |
| 5 | sphere | -27.955 | 2.25 | 1.58913 / 61.1526 | surface 6 in the patent |
| 6 | sphere | -24.919 | 0.3 | air | surface 7 in the patent |
| 7 | sphere | 61.206 | 1 | 1.762 / 40.1002 | surface 8 in the patent |
| 8 | sphere | 20.058 | 0.3 | air | surface 9 in the patent |
| 9 | sphere | 15.427 | 0.8 | 1.90366 / 31.315 | surface 10 in the patent |
| 10 | sphere | 9.75 | 2.66 | 1.53775 / 74.7031 | surface 11 in the patent |
| 11 | sphere | 20.974 | 1.36 | air | surface 12 in the patent |
| 12 | sphere | infinity | 2.45 | air | stop |
| 13 | sphere | -21.118 | 0.6 | 1.53775 / 74.7031 | surface 13 in the patent |
| 14 | sphere | -39.217 | 2.64 | air | surface 14 in the patent |
| 15 | even asphere | 25.408 | 4.68 | 1.58913 / 61.1526 | surface 15 in the patent |
| 16 | even asphere | -20.601 | 0.3 | air | surface 16 in the patent |
| 17 | sphere | 40.902 | 0.8 | 1.6228 / 57.0527 | surface 17 in the patent |
| 18 | sphere | 21.739 | 2.09 | air | surface 18 in the patent |
| 19 | sphere | 202.603 | 6.92 | 1.85478 / 24.799 | surface 19 in the patent |
| 20 | sphere | -13.233 | 1 | 1.9165 / 31.6041 | surface 20 in the patent |
| 21 | sphere | 31.574 | 14.44 | air | surface 21 in the patent |
| 22 | sphere | 57.162 | 10.71 | 1.497 / 81.5459 | surface 22 in the patent |
| 23 | sphere | -48.198 | d23 | air | surface 23 in the patent |
| 24 | sphere | 41.474 | 7.01 | 1.801 / 34.9674 | surface 24 in the patent |
| 25 | sphere | 238.171 | d25 | air | surface 25 in the patent |
| 26 | sphere | -169.741 | 1.2 | 1.85478 / 24.799 | surface 26 in the patent |
| 27 | sphere | 161.202 | 8.88 | air | surface 27 in the patent |
| 28 | sphere | -35.153 | 1.8 | 1.83481 / 42.7253 | surface 28 in the patent |
| 29 | sphere | infinity | 0.3 | air | surface 29 in the patent |
| 30 | even asphere | 60.438 | 3 | 1.53046 / 55.8 | surface 30 in the patent |
| 31 | even asphere | 31.695 | d31 | air | surface 31 in the patent |
| 32 | even asphere | -29.909 | 5.3 | 1.53046 / 55.8 | surface 32 in the patent |
| 33 | even asphere | -27.268 | d33 | air | surface 33 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 0 | mirror | flat folding mirror, surface 34 in the patent |
| 36 | coordinate break |  | -83.91 |  |  |
| 37 | coordinate break |  | 0 |  |  |
| 38 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 35 in the patent |
| 39 | coordinate break |  | d39 |  |  |
| 40 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1783 | -2.9102E-05 | -1.1652E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -64.9202 | 1.9295E-05 | 1.8481E-07 | 0 | 0 | 0 | 0 | 0 |
| 15 | 1.2261 | -2.1678E-05 | -5.2896E-08 | 0 | 0 | 0 | 0 | 0 |
| 16 | -1.3435 | 9.7955E-06 | -3.9413E-08 | 0 | 0 | 0 | 0 | 0 |
| 30 | 0.9126 | -2.8961E-05 | 2.2669E-08 | 1.1944E-10 | -4.9118E-13 | 8.374E-16 | -7.14034E-19 | 2.47551E-22 |
| 31 | -4.2646 | -4.3867E-05 | 8.2194E-08 | -1.1309E-10 | 8.9692E-14 | -3.3502E-17 | 0 | 0 |
| 32 | -0.7468 | -1.8382E-05 | 7.494E-10 | -4.3494E-12 | 1.4576E-13 | -2.0156E-16 | 8.25756E-20 | 0 |
| 33 | -1.0966 | -1.599E-05 | -1.1268E-08 | 4.7986E-11 | -1.5373E-13 | 4.1252E-16 | -4.44079E-19 | 1.65614E-22 |

| term | surface 38 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.0821E-02 |
| x^0 y^2 | -1.1254E-03 |
| x^2 y^1 | 1.1482E-04 |
| x^0 y^3 | -2.3053E-04 |
| x^4 y^0 | -9.6864E-07 |
| x^2 y^2 | 7.8797E-06 |
| x^0 y^4 | -5.2503E-07 |
| x^4 y^1 | -4.5413E-08 |
| x^2 y^3 | 1.7411E-07 |
| x^0 y^5 | 3.7066E-08 |
| x^6 y^0 | 1.6826E-10 |
| x^4 y^2 | -2.4090E-09 |
| x^2 y^4 | 9.8546E-10 |
| x^0 y^6 | 4.3972E-10 |
| x^6 y^1 | 1.9934E-12 |
| x^4 y^3 | -5.8024E-11 |
| x^2 y^5 | -1.2594E-11 |
| x^0 y^7 | -2.2947E-14 |
| x^8 y^0 | -1.9874E-14 |
| x^6 y^2 | 1.2852E-13 |
| x^4 y^4 | -5.5519E-13 |
| x^2 y^6 | -1.1902E-13 |
| x^0 y^8 | -1.8461E-14 |
| x^8 y^1 | 2.7985E-16 |
| x^6 y^3 | 3.2797E-15 |
| x^4 y^5 | -1.2440E-15 |
| x^2 y^7 | 7.3482E-16 |
| x^0 y^9 | 3.2915E-17 |
| x^10 y^0 | 1.7806E-18 |
| x^8 y^2 | 6.1984E-18 |
| x^6 y^4 | 2.3345E-17 |
| x^4 y^6 | 7.7410E-18 |
| x^2 y^8 | 8.6880E-18 |
| x^0 y^10 | 9.8187E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 34 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 36 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 37 | 0 | 22.03 | 12.71 | 0 | 0 | decenter first |
| 39 | 0 | 0 | -12.71 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 1 | 1062.6 | mm | 10.6 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 2 | 1328.3 | mm | 13.3 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 3 | 1771 | mm | 17.7 | printed | screen of 80 inches, with the shape of the display |
| f_lens | focal length of the lens part, surfaces 3 to 33 | position 3 | 20.63 | mm | 0.08 | printed | Table 7, 20 degrees |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- The term x^4 y^2 (C_24) is missing in the table of the freeform mirror, and without it the picture
  is bent and blurred away from the middle. Its value -2.4090E-09 is calculated here: the correction
  that x^4 needs is exactly proportional to y^2, and one number makes the picture sharp and straight
  at all three screen sizes.
- Misprint corrected: the distance behind the cover glass is printed as 28.00. 29.00 is right, as in
  the other two examples: the printed BF/Y = 3.45 needs a back distance of 31.0, and the blur falls
  from 0.13 mm to 0.003 mm.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 0.1 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 2 um at the middle, the sides and the corners; with 0.12 it is at most 3 um in the
  middle and at the middle of the sides. The outermost rays of the full cone go astray at the upper
  corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
