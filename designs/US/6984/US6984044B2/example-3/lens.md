# US6984044B2, example 3: lens group and free-form mirrors for a slanted screen

- lens: US6984044B2/example-3
- source: US6984044B2
- example: Numerical Example 3, in text.md
- type: projection
- elements: 12
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

6 round glass lenses and 5 free-form mirrors throw the picture of a small panel (18 mm x 10 mm)
onto the screen of a rear projector (1362 mm x 754 mm). The light meets the middle of the screen
at 42.6 degrees, and the mirrors keep the picture rectangular and sharp. There is an intermediate
picture among the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as a shift and a tilt from surface 1 of its table
  (CODE V, positive ADE turns the other way). The shifts, tilts and distances here were calculated
  from these numbers. Flat dummy surfaces in air are left out; surface 1 here is parallel to the
  panel.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.1667.
- Fields, object height in mm as (x, y): (0, 0), (0, 5), (0, -5), (9, 0), (9, 5), (9, -5).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.9999007 | 1.51633 / 64.1 | cover glass of the panel, surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 49.7106989 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 9.331368 | air | stop, surface STO (4) in the patent |
| 6 | sphere | -112.90012 | 3.452493 | 1.497 / 81.54 | surface 5 in the patent |
| 7 | sphere | -87.95475 | 0.588104 | air | surface 6 in the patent |
| 8 | sphere | -113.44236 | 3.534047 | 1.8044 / 39.59 | surface 7 in the patent |
| 9 | sphere | 481.88529 | 5.683481 | 1.618 / 63.33 | surface 8 in the patent |
| 10 | sphere | -56.81882 | 1.505363 | air | surface 9 in the patent |
| 11 | sphere | -29111.03765 | 7.3339 | 1.497 / 81.54 | surface 10 in the patent |
| 12 | sphere | -79.33847 | 0.964677 | air | surface 11 in the patent |
| 13 | sphere | -2973.93001 | 0.252046 | 1.72047 / 34.71 | surface 12 in the patent |
| 14 | sphere | 85.13274 | 7.979079 | 1.618 / 63.33 | surface 13 in the patent |
| 15 | sphere | -137.1281 | 70.015056 | air | surface 14 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -98.6776706 | mirror | surface 15 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 104.2207804 | mirror | surface 16 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | -128.9846525 | mirror | surface 17 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 129.3525845 | mirror | surface 18 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | -864.9028058 | mirror | surface 19 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 17 | surface 19 | surface 21 | surface 23 | surface 25 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.861100E-04 | -0.0010726 | -6.518700E-04 | -4.975700E-05 | -0.003875 |
| x^0 y^2 | -8.015300E-05 | -4.307400E-04 | -0.0011063 | -0.0016663 | -0.00307 |
| x^2 y^1 | -3.849700E-06 | -2.103900E-05 | -1.523800E-05 | -7.948500E-06 | 1.555600E-05 |
| x^0 y^3 | -2.139000E-06 | -9.962700E-06 | -7.697300E-06 | -1.820300E-05 | 1.040100E-05 |
| x^4 y^0 | -4.611300E-09 | -2.483400E-08 | 3.320400E-08 | 7.634700E-08 | 3.816700E-08 |
| x^2 y^2 | -1.907800E-08 | -1.877200E-07 | 3.391900E-08 | -1.575800E-07 | -4.312600E-08 |
| x^0 y^4 | -4.661200E-08 | -1.754900E-07 | -5.356600E-08 | -7.419100E-07 | -5.348000E-08 |
| x^4 y^1 | 3.412200E-11 | -2.264600E-09 | -1.105600E-09 | -1.872000E-09 | -5.376400E-10 |
| x^2 y^3 | 3.335700E-10 | -2.537400E-09 | -1.237200E-10 | -9.405700E-09 | -7.197400E-10 |
| x^0 y^5 | 2.941200E-10 | -8.532200E-10 | 7.863200E-10 | -5.993100E-09 | -3.887100E-10 |
| x^6 y^0 | -4.024400E-12 | -1.647400E-11 | -1.827200E-12 | -2.794100E-12 | 2.004600E-12 |
| x^4 y^2 | -1.408800E-11 | -3.084600E-11 | 1.143000E-11 | -3.518700E-11 | 8.829700E-14 |
| x^2 y^4 | 2.949300E-11 | 1.944400E-12 | -2.405500E-12 | -1.806300E-10 | 4.439900E-12 |
| x^0 y^6 | 1.162400E-11 | -1.486800E-11 | -2.792400E-12 | -9.901900E-11 | 5.975700E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.6171269 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 8.5885628 | -10 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -19.996853 | 0 | 0 | decenter first |
| 18 | 0 | -35.9095983 | 5.003288 | 0 | 0 | decenter first |
| 20 | 0 | -48.5992637 | 5.000947 | 0 | 0 | decenter first |
| 22 | 0 | -46.9445242 | 2.496747 | 0 | 0 | decenter first |
| 24 | 0 | -53.5688636 | 2.566273 | 0 | 0 | decenter first |
| 26 | 0 | -313.5970926 | 22.600331 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_lenses | focal length of the lens group | without the mirrors | 70.2 | mm | 0.28 | printed | table 6, f_a |
| hx | image height in x | object height x = 9 mm | 681.0 | mm | 5.4 | printed | table 6, size of the screen |
| hy | half image height in y | from object height y = -5 mm to 5 mm | 377.0 | mm | 3.0 | printed | table 6, size of the screen |
| a | angle of incidence on the screen | middle of the picture | 42.6 | deg | 0.2 | printed | table 6 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The mirrors have a printed radius besides their free-form terms. It is not used: with it added
  to the free-form terms there is no picture at all. With the terms alone the picture is sharp and
  has the printed size.
- Table 6 of the patent calls the longer side of the panel vertical. In the trace the longer side
  is x, across the plane in which the mirrors are tilted.
- The patent gives glass names only. The index and Abbe numbers are those of the Ohara catalog.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
