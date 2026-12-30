# Ultra-short-throw projector lens, 14 lenses and a freeform mirror

- lens: US9244257B2/embodiment-2
- source: US9244257B2
- example: Second embodiment, in text.md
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
| 1 | 48 | 8.31 | 7.71 | 9.56 | 43.42 | 239.64 |
| 2 | 60 | 8.64 | 7.49 | 7.57 | 45.3 | 291.73 |
| 3 | 80 | 8.83 | 7.34 | 5.45 | 47.38 | 378.48 |

The positions are the three screen sizes of the patent. The columns are the distances d19 (DA in the
patent), d21 (DB in the patent), d25 (DC in the patent), d29 (DD in the patent), d35 (DE in the
patent).

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | 1.5168 / 64.2 | surface 2 in the patent |
| 2 | sphere | infinity | 28 | air | surface 3 in the patent |
| 3 | even asphere | 16.92 | 4.15 | 1.48749 / 70.4412 | surface 4 in the patent |
| 4 | even asphere | -86.202 | 2.04 | air | surface 5 in the patent |
| 5 | sphere | 30.4 | 1 | 1.84666 / 23.7779 | surface 6 in the patent |
| 6 | sphere | 19.376 | 4.94 | air | surface 7 in the patent |
| 7 | sphere | 45.51 | 6.27 | 1.57099 / 50.7999 | surface 8 in the patent |
| 8 | sphere | -9.519 | 0.8 | 1.834 / 37.1605 | surface 9 in the patent |
| 9 | sphere | -16.682 | 0.1 | air | surface 10 in the patent |
| 10 | sphere | infinity | 0.3 | air | stop |
| 11 | sphere | 71.073 | 3.07 | 1.48749 / 70.4412 | surface 11 in the patent |
| 12 | sphere | -17.224 | 0.3 | air | surface 12 in the patent |
| 13 | sphere | -76.088 | 1.08 | 1.83481 / 42.7253 | surface 13 in the patent |
| 14 | sphere | 19.237 | 3.32 | air | surface 14 in the patent |
| 15 | sphere | -24.803 | 9.78 | 1.51742 / 52.4309 | surface 15 in the patent |
| 16 | sphere | -9.691 | 0.9 | 1.816 / 46.6206 | surface 16 in the patent |
| 17 | sphere | -21.668 | 5.46 | air | surface 17 in the patent |
| 18 | sphere | 65.62 | 5.3 | 1.6727 / 32.0992 | surface 18 in the patent |
| 19 | sphere | -44.454 | d19 | air | surface 19 in the patent |
| 20 | sphere | 32.573 | 3.38 | 1.60342 / 38.0273 | surface 20 in the patent |
| 21 | sphere | 72.964 | d21 | air | surface 21 in the patent |
| 22 | sphere | -23.546 | 1 | 1.90366 / 31.315 | surface 22 in the patent |
| 23 | sphere | -139.608 | 5.49 | air | surface 23 in the patent |
| 24 | even asphere | -34.063 | 1.8 | 1.53046 / 55.8 | surface 24 in the patent |
| 25 | even asphere | 49.884 | d25 | air | surface 25 in the patent |
| 26 | even asphere | -35.541 | 1.8 | 1.53046 / 55.8 | surface 26 in the patent |
| 27 | even asphere | -154.897 | 1.77 | air | surface 27 in the patent |
| 28 | even asphere | 312.746 | 6.61 | 1.53046 / 55.8 | surface 28 in the patent |
| 29 | even asphere | -32.153 | d29 | air | surface 29 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0 | mirror | flat folding mirror, surface 30 in the patent |
| 32 | coordinate break |  | -68.26 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | XY polynomial | infinity | 0 | mirror | freeform mirror, surface 31 in the patent |
| 35 | coordinate break |  | d35 |  |  |
| 36 | sphere | infinity |  |  | image, the screen |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.879 | -8.147E-06 | 7.963E-07 | -2.359E-08 | 8.74E-10 | -1.631E-11 | 1.926E-13 | -1.267E-15 | 3.416E-18 | 4.068E-21 |
| 4 | 0 | 0.0001154 | 9.967E-07 | -1.776E-08 | 6.499E-10 | -7.829E-12 | 4.256E-14 | 0 | 0 | 0 |
| 24 | -0.0404 | 2.788E-06 | -2.383E-07 | 3.201E-09 | -2.145E-11 | 1.055E-13 | -4.443E-16 | 1.378E-18 | -2.488E-21 | 1.875E-24 |
| 25 | -0.2134 | -7.826E-05 | 1.602E-07 | 2.303E-10 | -4.612E-12 | 2.533E-14 | -8.935E-17 | 2.026E-19 | -2.604E-22 | 1.399E-25 |
| 26 | 0 | 0.0001274 | -1.491E-06 | 8.274E-09 | -2.989E-11 | 8.213E-14 | -1.793E-16 | 2.831E-19 | -2.691E-22 | 1.11E-25 |
| 27 | 0 | 9.022E-05 | -1.202E-06 | 7.918E-09 | -4.107E-11 | 1.534E-13 | -3.773E-16 | 5.706E-19 | -4.764E-22 | 1.665E-25 |
| 28 | 0 | -5.948E-05 | -2.365E-08 | 4.093E-09 | -4.144E-11 | 2.085E-13 | -6.04E-16 | 1.018E-18 | -9.269E-22 | 3.522E-25 |
| 29 | -0.4278 | -2.395E-05 | -1.792E-07 | 2.959E-09 | -2.254E-11 | 1.064E-13 | -3.047E-16 | 5.085E-19 | -4.554E-22 | 1.69E-25 |

| term | surface 34 |
|---|---|
| K | 0 |
| x^2 y^0 | 1.2974E-02 |
| x^0 y^2 | 1.0016E-02 |
| x^2 y^1 | -1.8057E-05 |
| x^0 y^3 | -1.4660E-04 |
| x^4 y^0 | -1.5530E-06 |
| x^2 y^2 | 1.2966E-06 |
| x^0 y^4 | -1.9642E-06 |
| x^4 y^1 | -2.0682E-08 |
| x^2 y^3 | 1.1516E-07 |
| x^0 y^5 | 1.5877E-08 |
| x^6 y^0 | 5.9787E-10 |
| x^4 y^2 | -6.7728E-10 |
| x^2 y^4 | 1.5581E-09 |
| x^0 y^6 | 5.1414E-10 |
| x^6 y^1 | 9.4263E-12 |
| x^4 y^3 | -3.7110E-11 |
| x^2 y^5 | -1.4921E-11 |
| x^0 y^7 | -1.1494E-13 |
| x^8 y^0 | -1.3005E-13 |
| x^6 y^2 | 1.9814E-13 |
| x^4 y^4 | -2.6621E-13 |
| x^2 y^6 | -2.5121E-13 |
| x^0 y^8 | -4.3397E-14 |
| x^8 y^1 | -1.0627E-15 |
| x^6 y^3 | 7.6546E-15 |
| x^4 y^5 | 7.5943E-15 |
| x^2 y^7 | 2.3787E-15 |
| x^0 y^9 | 8.5541E-17 |
| x^10 y^0 | 1.3608E-17 |
| x^8 y^2 | 9.9039E-18 |
| x^6 y^4 | 9.1950E-17 |
| x^4 y^6 | 1.0020E-16 |
| x^2 y^8 | 4.0743E-17 |
| x^0 y^10 | 4.5165E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 30 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 32 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 7.14 | 8.65 | 0 | 0 | decenter first |
| 35 | 0 | 0 | -8.65 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| width_48 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 1 | 1033.9 | mm | 15.5 | printed | screen of 48 inches, with the shape of the display |
| width_60 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 2 | 1292.3 | mm | 19.4 | printed | screen of 60 inches, with the shape of the display |
| width_80 | width of the picture on the screen, twice the x of the middle ray (through the center of the stop) from the point (6.912, 5.63) of the display | position 3 | 1723.1 | mm | 25.8 | printed | screen of 80 inches, with the shape of the display |
| y_f | 12.115 (distance of the farthest corner of the display from the axis, in mm) divided by the focal length of the lens part, surfaces 3 to 29 | position 3 | 0.598 |  | 0.002 | printed | Table 26, Expression 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the display as surface 1. Here it is the object, and surface 1 is the front of
  its cover glass.
- The patent prints the places Y, Z of the two mirrors behind the last lens and their angles for the
  largest picture. The shifts and tilts here follow from them. The distance between the two mirrors
  stays the same at all positions.
- The blur grows towards the upper corners. The aspheric terms up to the 20th power are printed with
  four digits only, and that is enough to explain it: half of the last digit of one term (A16 of
  surface 28 of the patent) already shifts the picture there by more than its blur.
- Check: at all three positions the middle rays land on a straight-edged picture of the printed size
  within 1.2 %. The blur (rms radius, as seen on the display) of thin beams of numerical aperture
  0.05 is at most 662 um at the middle, the sides and the corners; with 0.12 it is at most 379 um in
  the middle and at the middle of the sides. The outermost rays of the full cone go astray at the
  upper corners; the real lens may cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
