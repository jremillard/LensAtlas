# Ultra-short-throw projector lens, 15 lenses and a freeform mirror

- lens: US9523842B2/embodiment-1-example-2
- source: US9523842B2
- example: First embodiment, second example, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a projector that stands very close to the wall, by Ricoh, from the patent
"Projection device and projection system". It has 15 lens elements. A flat mirror behind them folds
the light, and a concave freeform mirror throws it on the screen. The glasses are chosen so that
heat does not shift the focus. Three screen sizes are given, from 60 to 100 inches.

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
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 5.31), (7.2576, 5.31), (0, 9.3924), (0, 1.2276),
  (7.2576, 9.3924), (7.2576, 1.2276).
- Image: surface 38, plane.

| position | screen diagonal (inch) | d21 | d23 | d29 | d31 | d37 |
|---|---|---|---|---|---|---|
| 1 | 60 | 2 | 4.81 | 23.02 | 49.7 | 297.04 |
| 2 | 80 | 3.03 | 4.48 | 18.46 | 53.56 | 385.42 |
| 3 | 100 | 3.54 | 4.31 | 16.08 | 55.59 | 473.41 |

The positions are the three screen sizes of the patent. The columns are the distances d21 (DA in the
patent), d23 (DB in the patent), d29 (DC in the patent), d31 (DD in the patent), d37 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.51633 / 64.142 | surface 2 in the patent |
| 2 | sphere | infinity | 29 | air | surface 3 in the patent |
| 3 | even asphere | 15.425 | 6 | 1.497 / 81.5459 | surface 4 in the patent |
| 4 | even asphere | -77.187 | 1.79 | air | surface 5 in the patent |
| 5 | sphere | 52.89 | 0.7 | 1.85478 / 24.799 | surface 6 in the patent |
| 6 | sphere | 29.58 | 1.14 | air | surface 7 in the patent |
| 7 | sphere | 15.516 | 0.8 | 1.90366 / 31.315 | surface 8 in the patent |
| 8 | sphere | 9.94 | 2.6 | 1.53775 / 74.7031 | surface 9 in the patent |
| 9 | sphere | 20.056 | 1.44 | air | surface 10 in the patent |
| 10 | sphere | infinity | 2.55 | air | stop |
| 11 | sphere | -19.611 | 0.7 | 1.53775 / 74.7031 | surface 11 in the patent |
| 12 | sphere | -42.699 | 2.01 | air | surface 12 in the patent |
| 13 | even asphere | 26.678 | 4.58 | 1.58913 / 61.1526 | surface 13 in the patent |
| 14 | even asphere | -19.882 | 0.3 | air | surface 14 in the patent |
| 15 | sphere | 41.592 | 0.8 | 1.816 / 46.6206 | surface 15 in the patent |
| 16 | sphere | 21.739 | 1.48 | air | surface 16 in the patent |
| 17 | sphere | 58.13 | 6.06 | 1.85478 / 24.799 | surface 17 in the patent |
| 18 | sphere | -12.87 | 1 | 1.9165 / 31.6041 | surface 18 in the patent |
| 19 | sphere | 27.86 | 17.1 | air | surface 19 in the patent |
| 20 | sphere | 75.931 | 9.74 | 1.59522 / 67.7357 | surface 20 in the patent |
| 21 | sphere | -48.799 | d21 | air | surface 21 in the patent |
| 22 | sphere | 37.217 | 6.17 | 1.757 / 47.8232 | surface 22 in the patent |
| 23 | sphere | 90.427 | d23 | air | surface 23 in the patent |
| 24 | sphere | 666.346 | 2 | 1.9165 / 31.6041 | surface 24 in the patent |
| 25 | sphere | 75.497 | 9.76 | air | surface 25 in the patent |
| 26 | sphere | -38.36 | 2.2 | 1.83481 / 42.7253 | surface 26 in the patent |
| 27 | sphere | 964.042 | 0.3 | air | surface 27 in the patent |
| 28 | even asphere | 47.073 | 3 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | 27.388 | d29 | air | surface 29 in the patent |
| 30 | even asphere | -34.791 | 5.3 | 1.53046 / 55.8 | surface 30 in the patent |
| 31 | even asphere | -30.585 | d31 | air | surface 31 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 0 | mirror | flat folding mirror, surface 32 in the patent |
| 34 | coordinate break |  | -82.93 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 33 in the patent |
| 37 | coordinate break |  | d37 |  |  |
| 38 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1378 | -2.0241E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -78.3049 | 2.1652E-05 | 1.406E-07 | 0 | 0 | 0 | 0 | 0 |
| 13 | 1.7996 | -2.3606E-05 | -6.0352E-08 | 0 | 0 | 0 | 0 | 0 |
| 14 | -1.0833 | 1.2898E-05 | -4.7269E-08 | 0 | 0 | 0 | 0 | 0 |
| 28 | -4.2758 | -2.2742E-05 | -2.7249E-08 | 3.2226E-10 | -9.0197E-13 | 1.2636E-15 | -9.26832E-19 | 2.87074E-22 |
| 29 | -1.6081 | -5.5024E-05 | 8.3205E-08 | -7.546E-11 | 2.3101E-14 | 0 | 0 | 0 |
| 30 | -0.2509 | -3.4657E-05 | 4.925E-08 | -1.3282E-10 | 3.8358E-13 | -4.1608E-16 | 1.5424E-19 | 0 |
| 31 | -0.7157 | -2.6314E-05 | 1.8397E-08 | -2.4843E-11 | -6.185E-14 | 4.0889E-16 | -5.11951E-19 | 1.97594E-22 |

| term | surface 36 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.0582E-02 |
| x^0 y^2 | -8.2531E-04 |
| x^2 y^1 | 9.9460E-05 |
| x^0 y^3 | -2.2150E-04 |
| x^4 y^0 | -7.4734E-07 |
| x^2 y^2 | 7.7163E-06 |
| x^0 y^4 | -3.5768E-07 |
| x^4 y^1 | -2.8343E-08 |
| x^2 y^3 | 1.8056E-07 |
| x^0 y^5 | 3.8225E-08 |
| x^6 y^0 | 1.1049E-10 |
| x^4 y^2 | -1.9860E-09 |
| x^2 y^4 | 1.0935E-09 |
| x^0 y^6 | 4.2954E-10 |
| x^6 y^1 | -2.2417E-12 |
| x^4 y^3 | -5.5901E-11 |
| x^2 y^5 | -1.3183E-11 |
| x^0 y^7 | -1.7253E-13 |
| x^8 y^0 | -1.6625E-14 |
| x^6 y^2 | 3.3160E-15 |
| x^4 y^4 | -5.9419E-13 |
| x^2 y^6 | -1.2863E-13 |
| x^0 y^8 | -1.7223E-14 |
| x^8 y^1 | 3.3385E-16 |
| x^6 y^3 | 1.8374E-15 |
| x^4 y^5 | -1.5395E-15 |
| x^2 y^7 | 8.8023E-16 |
| x^0 y^9 | 6.2272E-17 |
| x^10 y^0 | 1.5129E-18 |
| x^8 y^2 | 7.2133E-18 |
| x^6 y^4 | 1.7912E-17 |
| x^4 y^6 | 8.4900E-18 |
| x^2 y^8 | 1.0211E-17 |
| x^0 y^10 | 1.1251E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 34 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 35 | 0 | 21.89 | 12.8 | 0 | 0 | decenter first |
| 37 | 0 | 0 | -12.8 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 1 | 1328.3 | mm | 13.3 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 2 | 1771 | mm | 17.7 | printed | screen of 80 inches, with the shape of the display |
| width_100 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.31) of the display | position 3 | 2213.8 | mm | 22.1 | printed | screen of 100 inches, with the shape of the display |
| f_lens | focal length of the lens part, surfaces 3 to 31 | position 3 | 20.19 | mm | 0.08 | printed | Table 14, 20 degrees |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- The term x^4 y^2 (C_24) is missing in the table of the freeform mirror, and without it the picture
  is bent and blurred away from the middle. Its value -1.9860E-09 is calculated here: the term x^4
  y^6 (C_62) is missing too, with 8.4900E-18 calculated here. The two numbers make the picture sharp
  and straight at all three screen sizes.
- Misprint corrected: the patent says that the surfaces 15 and 16 are aspheres. The terms belong to
  the surfaces 13 and 14, the lens of L-BAL35 glass that is aspheric in the other examples. With
  them there the picture is sharp.
- Misprint corrected: the distance behind the cover glass is printed as 28.00. 29.00 is right, as in
  the other two examples: the printed BF/Y = 3.45 needs a back distance of 31.0, and the blur falls
  from 0.13 mm to 0.003 mm.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 0.1 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 2 um at the middle, the sides and the corners; with 0.12 it is at most 3 um in the
  middle and at the middle of the sides. The outermost rays of the full cone go astray at the upper
  corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
