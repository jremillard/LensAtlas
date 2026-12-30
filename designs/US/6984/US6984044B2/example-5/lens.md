# US6984044B2, example 5: lens group and free-form mirrors for a slanted screen

- lens: US6984044B2/example-5
- source: US6984044B2
- example: Numerical Example 5, in text.md
- type: projection
- elements: 10
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

5 round glass lenses and 4 free-form mirrors throw the picture of a small panel (18 mm x 10 mm)
onto the screen of a rear projector (1358 mm x 758 mm). The light meets the middle of the screen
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
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.9999007 | 1.51633 / 64.1 | cover glass of the panel, surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 49.7489971 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 6.902949 | air | stop, surface STO (4) in the patent |
| 6 | sphere | -97.52818 | 6.263529 | 1.48749 / 70.23 | surface 5 in the patent |
| 7 | sphere | -38.9856 | 4.655548 | air | surface 6 in the patent |
| 8 | sphere | -98.94172 | 3.131765 | 1.834 / 37.16 | surface 7 in the patent |
| 9 | sphere | 143.10183 | 7.829411 | 1.51742 / 52.43 | surface 8 in the patent |
| 10 | sphere | -57.77868 | 2.393269 | air | surface 9 in the patent |
| 11 | sphere | -971.83795 | 3.131765 | 1.834 / 37.16 | surface 10 in the patent |
| 12 | sphere | 383.39484 | 12.527059 | 1.48749 / 70.23 | surface 11 in the patent |
| 13 | sphere | -81.6244 | 130 | air | surface 12 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -145.5443592 | mirror | surface 13 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 185.1303124 | mirror | surface 14 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -86.4463202 | mirror | surface 15 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 925.3097533 | mirror | surface 16 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.447600E-04 | 0.0011086 | 0.0028679 | 0.0063588 |
| x^0 y^2 | -0.0013316 | -0.0010977 | -3.005500E-04 | 0.0031073 |
| x^2 y^1 | 2.424700E-06 | 5.505400E-06 | 1.299200E-05 | -3.517100E-05 |
| x^0 y^3 | -2.700700E-07 | 2.275000E-06 | -6.219900E-06 | -1.516000E-05 |
| x^4 y^0 | -3.353500E-08 | -1.472200E-08 | -3.139800E-07 | -2.022000E-08 |
| x^2 y^2 | -5.127300E-08 | -5.954800E-08 | -3.017300E-08 | 1.932000E-07 |
| x^0 y^4 | -2.003600E-08 | -6.530100E-08 | 4.476600E-07 | 4.555200E-08 |
| x^4 y^1 | 1.404400E-10 | 3.141700E-10 | 6.723600E-09 | 1.627500E-09 |
| x^2 y^3 | 8.407200E-11 | 7.000300E-10 | 4.053100E-10 | 9.697800E-10 |
| x^0 y^5 | 1.545800E-11 | 4.465400E-10 | 6.883500E-10 | 3.929400E-10 |
| x^6 y^0 | 1.328300E-12 | -8.552700E-14 | 4.421000E-11 | 4.304200E-12 |
| x^4 y^2 | 2.468300E-12 | -2.320600E-12 | 4.310000E-11 | -1.651300E-11 |
| x^2 y^4 | -6.750400E-14 | -5.321000E-12 | -3.747700E-11 | -1.803300E-11 |
| x^0 y^6 | -1.105500E-12 | -1.497400E-11 | -2.629400E-10 | -1.333400E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.6171269 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 8.5953159 | -10 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 14 | 0 | 0 | decenter first |
| 16 | 0 | 36.2882849 | 27 | 0 | 0 | decenter first |
| 18 | 0 | -42.7407003 | -11.5 | 0 | 0 | decenter first |
| 20 | 0 | -39.3958584 | -4.451165 | 0 | 0 | decenter first |
| 22 | 0 | -337.6786339 | -22.481165 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_lenses | focal length of the lens group | without the mirrors | 98.85 | mm | 0.4 | printed | table 6, f_a |
| hx | image height in x | object height x = 9 mm | 679.0 | mm | 5.4 | printed | table 6, size of the screen |
| hy | half image height in y | from object height y = -5 mm to 5 mm | 379.0 | mm | 3.0 | printed | table 6, size of the screen |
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
