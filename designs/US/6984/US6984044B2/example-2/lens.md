# US6984044B2, example 2: lens group and free-form mirrors for a slanted screen

- lens: US6984044B2/example-2
- source: US6984044B2
- example: Numerical Example 2, in text.md
- type: projection
- elements: 12
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

7 round glass lenses and 3 free-form mirrors throw the picture of a small panel (19 mm x 14 mm)
onto the screen of a rear projector (1314 mm x 966 mm). The light meets the middle of the screen
at 50.9 degrees, and the mirrors keep the picture rectangular and sharp. There is an intermediate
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
- Numerical aperture at the object 0.2083.
- Fields, object height in mm as (x, y): (0, 0), (0, 7), (0, -7), (9.5, 0), (9.5, 7), (9.5, -7).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.0000002 | 1.51633 / 64.1 | cover glass of the panel, surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 47.2189115 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 0.1 | air | stop, surface STO (4) in the patent |
| 6 | sphere | 51.55033 | 6 | 1.84666 / 23.78 | surface 5 in the patent |
| 7 | sphere | 799.18006 | 11.462223 | air | surface 6 in the patent |
| 8 | sphere | -371.00181 | 2 | 1.76182 / 26.52 | surface 7 in the patent |
| 9 | sphere | 35.66047 | 0 | air | surface 8 in the patent |
| 10 | sphere | 35.66047 | 7.524273 | 1.48749 / 70.23 | surface 9 in the patent |
| 11 | sphere | -49.42587 | 2.1 | air | surface 10 in the patent |
| 12 | sphere | 333.80929 | 8 | 1.48749 / 70.23 | surface 12 in the patent |
| 13 | sphere | -26.69819 | 0 | air | surface 13 in the patent |
| 14 | sphere | -26.69819 | 2 | 1.76182 / 26.52 | surface 14 in the patent |
| 15 | sphere | -75.89572 | 19.838195 | air | surface 15 in the patent |
| 16 | sphere | -144.20675 | 1.9 | 1.64769 / 33.79 | surface 16 in the patent |
| 17 | sphere | 220.20414 | 0 | air | surface 17 in the patent |
| 18 | sphere | 220.20414 | 6.363705 | 1.84666 / 23.78 | surface 18 in the patent |
| 19 | sphere | -86.83039 | 135.842405 | air | surface 19 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | -145.4185048 | mirror | surface 20 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 143.8075073 | mirror | surface 21 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | -249.2268035 | mirror | surface 22 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 270.000001 | mirror | flat folding mirror, surface 23 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 21 | surface 23 | surface 25 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.0011891 | 0.0045729 | -1.111100E-04 |
| x^0 y^2 | 0.0015692 | 0.0031081 | -4.752400E-04 |
| x^2 y^1 | -1.877300E-05 | 1.920400E-05 | -3.159400E-06 |
| x^0 y^3 | -2.540200E-05 | 1.220000E-05 | -5.560000E-08 |
| x^4 y^0 | 1.270400E-07 | 2.935500E-08 | -3.227600E-09 |
| x^2 y^2 | 7.812200E-07 | 1.230400E-07 | 2.769400E-08 |
| x^0 y^4 | 3.938000E-07 | 4.803600E-08 | 1.516700E-08 |
| x^4 y^1 | -3.956200E-09 | 4.434200E-10 | 1.180800E-10 |
| x^2 y^3 | -9.628500E-09 | 1.458100E-09 | -2.145500E-11 |
| x^0 y^5 | -1.423600E-09 | 9.376200E-10 | -2.328100E-10 |
| x^6 y^0 | 1.967200E-11 | -8.772100E-13 | -1.988900E-13 |
| x^4 y^2 | 1.708200E-11 | -1.338500E-12 | -1.308300E-12 |
| x^2 y^4 | 3.858100E-11 | 2.078400E-12 | -1.648600E-12 |
| x^0 y^6 | -5.963100E-12 | 3.195600E-12 | 1.234300E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.7439479 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -9.8222903 | 12 | 0 | 0 | decenter first |
| 20 | 0 | -25 | 12 | 0 | 0 | decenter first |
| 22 | 0 | 66.7084832 | -6 | 0 | 0 | decenter first |
| 24 | 0 | 42.8161973 | 26.595876 | 0 | 0 | decenter first |
| 26 | 0 | 245.7356322 | -7.404124 | 0 | 0 | decenter first |
| 28 | 0 | 345.5842394 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_lenses | focal length of the lens group | without the mirrors | 59.52 | mm | 0.24 | printed | table 6, f_a |
| hx | image height in x | object height x = 9.5 mm | 657.0 | mm | 5.3 | printed | table 6, size of the screen |
| hy | half image height in y | from object height y = -7 mm to 7 mm | 483.0 | mm | 3.9 | printed | table 6, size of the screen |
| a | angle of incidence on the screen | middle of the picture | 50.9 | deg | 0.2 | printed | table 6 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: the radius of surface 14, which is cemented to surface 13 (-26.69819), is printed as
  26.69819 without the minus sign. With -26.69819 the focal length of the lens group is 59.51 mm,
  as printed (59.52), and the picture is sharp; with the printed sign it is 22.5 mm.
- The mirrors have a printed radius besides their free-form terms. It is not used: with it added
  to the free-form terms there is no picture at all. With the terms alone the picture is sharp and
  has the printed size.
- Table 6 of the patent calls the longer side of the panel vertical. In the trace the longer side
  is x, across the plane in which the mirrors are tilted.
- The patent gives glass names only. The index and Abbe numbers are those of the Ohara catalog.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
