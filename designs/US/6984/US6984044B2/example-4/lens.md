# US6984044B2, example 4: lens group and free-form mirrors for a slanted screen

- lens: US6984044B2/example-4
- source: US6984044B2
- example: Numerical Example 4, in text.md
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
onto the screen of a rear projector (1350 mm x 758 mm). The light meets the middle of the screen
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
| 5 | sphere | infinity | 0.1 | air | stop, surface STO (4) in the patent |
| 6 | sphere | 135.5634 | 3.606311 | 1.48749 / 70.23 | surface 5 in the patent |
| 7 | sphere | -45.08961 | 0.1 | air | surface 6 in the patent |
| 8 | sphere | -83.16624 | 1.803156 | 1.834 / 37.16 | surface 7 in the patent |
| 9 | sphere | 61.50079 | 4.507888 | 1.51742 / 52.43 | surface 8 in the patent |
| 10 | sphere | -49.05173 | 0.1 | air | surface 9 in the patent |
| 11 | sphere | 114.18768 | 1.803156 | 1.834 / 37.16 | surface 10 in the patent |
| 12 | sphere | 76.19556 | 7.212622 | 1.48749 / 70.23 | surface 11 in the patent |
| 13 | sphere | -88.75271 | 70 | air | surface 12 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -69.890122 | mirror | surface 13 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 87.3266162 | mirror | surface 14 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | -68.2391026 | mirror | surface 15 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 913.2760963 | mirror | surface 16 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -5.426700E-04 | 0.0011806 | 0.0033408 | 0.0060434 |
| x^0 y^2 | -0.0015262 | -0.0014792 | -6.791200E-04 | 0.0037388 |
| x^2 y^1 | 6.563600E-06 | 2.060500E-05 | 9.041100E-06 | -2.843600E-05 |
| x^0 y^3 | 2.095500E-07 | 1.650500E-05 | 7.013200E-06 | -1.975600E-05 |
| x^4 y^0 | 5.294000E-09 | -9.283000E-08 | -1.080000E-06 | 5.381800E-08 |
| x^2 y^2 | 1.629500E-07 | 1.292900E-07 | 8.902600E-07 | 2.084300E-07 |
| x^0 y^4 | 1.141200E-07 | 2.776500E-07 | 3.525100E-07 | 1.277500E-07 |
| x^4 y^1 | 9.979100E-10 | 2.242600E-09 | 2.179200E-08 | 6.234500E-10 |
| x^2 y^3 | 4.786600E-12 | 3.181000E-10 | 7.156000E-09 | 2.228600E-09 |
| x^0 y^5 | 4.831100E-10 | 1.370900E-09 | 4.473500E-09 | 1.434500E-09 |
| x^6 y^0 | 3.540600E-11 | 2.101200E-11 | 4.609000E-10 | 1.179900E-12 |
| x^4 y^2 | -5.512000E-11 | -1.157700E-10 | -9.326700E-11 | 1.603100E-12 |
| x^2 y^4 | -6.886600E-11 | -1.228100E-10 | -2.234400E-10 | -3.053200E-11 |
| x^0 y^6 | -2.687100E-11 | -8.675200E-11 | 7.596200E-11 | -1.765700E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.6171269 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 8.5953159 | -10 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 14 | 0 | 0 | decenter first |
| 16 | 0 | 17.4255649 | 28 | 0 | 0 | decenter first |
| 18 | 0 | -21.7729705 | -16 | 0 | 0 | decenter first |
| 20 | 0 | -39.3978641 | -8 | 0 | 0 | decenter first |
| 22 | 0 | -368.9874944 | -20.53 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_lenses | focal length of the lens group | without the mirrors | 57.05 | mm | 0.23 | printed | table 6, f_a |
| hx | image height in x | object height x = 9 mm | 675.0 | mm | 5.4 | printed | table 6, size of the screen |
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
