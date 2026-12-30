# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9523842B2/embodiment-2-example-2
- source: US9523842B2
- example: Second embodiment, second example, in text.md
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
"Projection device and projection system". It has 14 lens elements. A flat mirror behind them folds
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
- Fields, object height in mm as (x, y): (0, 5.3), (7.2576, 5.3), (0, 9.3824), (0, 1.2176), (7.2576,
  9.3824), (7.2576, 1.2176).
- Image: surface 36, plane.

| position | screen diagonal (inch) | d21 | d23 | d27 | d29 | d35 |
|---|---|---|---|---|---|---|
| 1 | 60 | 2 | 10.98 | 20.43 | 52.85 | 344.33 |
| 2 | 80 | 3.63 | 10.41 | 18.06 | 54.16 | 446.01 |
| 3 | 100 | 4.54 | 10.1 | 16.64 | 54.98 | 547.63 |

The positions are the three screen sizes of the patent. The columns are the distances d21 (DA in the
patent), d23 (DB in the patent), d27 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.51633 / 64.142 | surface 2 in the patent |
| 2 | sphere | infinity | 29 | air | surface 3 in the patent |
| 3 | even asphere | 16.048 | 4.8 | 1.497 / 81.5459 | surface 4 in the patent |
| 4 | even asphere | -85.536 | 1.38 | air | surface 5 in the patent |
| 5 | sphere | 111.624 | 2.27 | 1.74 / 28.296 | surface 6 in the patent |
| 6 | sphere | 30.383 | 1.18 | air | surface 7 in the patent |
| 7 | sphere | 27.207 | 2.25 | 1.90366 / 31.315 | surface 8 in the patent |
| 8 | sphere | 13.755 | 3.12 | 1.53775 / 74.7031 | surface 9 in the patent |
| 9 | sphere | 63.887 | 0.82 | air | surface 10 in the patent |
| 10 | sphere | infinity | 3.42 | air | stop |
| 11 | sphere | -26.275 | 1 | 1.53775 / 74.7031 | surface 11 in the patent |
| 12 | sphere | -56.602 | 0.6 | air | surface 12 in the patent |
| 13 | even asphere | 24.766 | 4.21 | 1.58913 / 61.1526 | surface 13 in the patent |
| 14 | even asphere | -21.197 | 0.97 | air | surface 14 in the patent |
| 15 | sphere | 67.443 | 2.66 | 1.804 / 46.5834 | surface 15 in the patent |
| 16 | sphere | 21.739 | 1.1 | air | surface 16 in the patent |
| 17 | sphere | 43.073 | 5.6 | 1.85478 / 24.799 | surface 17 in the patent |
| 18 | sphere | -13.494 | 0.9 | 1.90366 / 31.315 | surface 18 in the patent |
| 19 | sphere | 27.364 | 12.92 | air | surface 19 in the patent |
| 20 | sphere | 47.244 | 7.6 | 1.603 / 65.4436 | surface 20 in the patent |
| 21 | sphere | -79.679 | d21 | air | surface 21 in the patent |
| 22 | sphere | 35.971 | 5.2 | 1.757 / 47.8232 | surface 22 in the patent |
| 23 | sphere | 64.935 | d23 | air | surface 23 in the patent |
| 24 | sphere | -46.113 | 2 | 1.7495 / 35.3325 | surface 24 in the patent |
| 25 | sphere | 85.115 | 3.69 | air | surface 25 in the patent |
| 26 | even asphere | 44.375 | 2 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | 23.826 | d27 | air | surface 27 in the patent |
| 28 | even asphere | -38.342 | 4.8 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -32.958 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -86.21 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.5845 | -2.6875E-05 | -4.6685E-08 | 0 | 0 | 0 | 0 | 0 |
| 4 | -102.0263 | 2.4705E-05 | 1.3539E-07 | 6.523E-10 | 0 | 0 | 0 | 0 |
| 13 | -0.2242 | -9.2289E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -0.8331 | 1.919E-05 | 5.8305E-09 | 0 | 0 | 0 | 0 | 0 |
| 26 | -12.1375 | -3.7845E-05 | -1.9499E-08 | 5.5908E-10 | -1.8734E-12 | 2.348E-15 | -2.27821E-19 | -1.0808E-21 |
| 27 | -1.7935 | -7.5892E-05 | 1.5352E-07 | -1.4244E-10 | -1.4842E-13 | 3.8953E-16 | -1.70315E-19 | 0 |
| 28 | -0.6513 | -4.8232E-05 | 1.1572E-07 | -5.0227E-10 | 1.8861E-12 | -2.8899E-15 | 1.53542E-18 | 0 |
| 29 | -1.406 | -3.6199E-05 | 3.1817E-08 | 3.8156E-11 | -6.7693E-13 | 2.9033E-15 | -4.39848E-18 | 2.24094E-21 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 9.6874E-03 |
| x^0 y^2 | 2.9464E-03 |
| x^2 y^1 | 8.1314E-05 |
| x^0 y^3 | -1.1148E-04 |
| x^4 y^0 | -6.5274E-07 |
| x^2 y^2 | 6.2819E-06 |
| x^0 y^4 | 9.3461E-07 |
| x^4 y^1 | -3.4747E-08 |
| x^2 y^3 | 1.4733E-07 |
| x^0 y^5 | 4.2726E-08 |
| x^6 y^0 | 8.8158E-11 |
| x^4 y^2 | -2.0275E-09 |
| x^2 y^4 | 1.0110E-09 |
| x^0 y^6 | 3.9459E-10 |
| x^6 y^1 | 6.1707E-13 |
| x^4 y^3 | -5.3383E-11 |
| x^2 y^5 | -8.8595E-12 |
| x^0 y^7 | -1.7197E-13 |
| x^8 y^0 | -9.1360E-15 |
| x^6 y^2 | 6.9171E-14 |
| x^4 y^4 | -6.1544E-13 |
| x^2 y^6 | -1.1323E-13 |
| x^0 y^8 | -8.4025E-15 |
| x^8 y^1 | 1.6700E-16 |
| x^6 y^3 | 1.9423E-15 |
| x^4 y^5 | -2.7748E-15 |
| x^2 y^7 | 3.9039E-16 |
| x^0 y^9 | 1.6027E-16 |
| x^10 y^0 | 7.7700E-19 |
| x^8 y^2 | 3.4642E-18 |
| x^6 y^4 | 1.4661E-17 |
| x^4 y^6 | -1.9400E-19 |
| x^2 y^8 | 6.7415E-18 |
| x^0 y^10 | 1.4757E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 19.53 | 13.4 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -13.4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.3) of the display | position 1 | 1328.3 | mm | 13.3 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.3) of the display | position 2 | 1771 | mm | 17.7 | printed | screen of 80 inches, with the shape of the display |
| width_100 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (7.2576, 5.3) of the display | position 3 | 2213.8 | mm | 22.1 | printed | screen of 100 inches, with the shape of the display |
| f_lens | focal length of the lens part, surfaces 3 to 29 | position 3 | 20.89 | mm | 0.08 | printed | Table 28, 20 degrees |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- The term x^4 y^2 (C_24) is missing in the table of the freeform mirror, and without it the picture
  is bent and blurred away from the middle. Its value -2.0275E-09 is calculated here: the term x^4
  y^6 (C_62) is missing too, with -1.9400E-19 calculated here. The two numbers make the picture
  sharp and straight at all three screen sizes.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 0.1 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 2 um at the middle, the sides and the corners; with 0.12 it is at most 3 um in the
  middle and at the middle of the sides. The outermost rays of the full cone go astray at the upper
  corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
