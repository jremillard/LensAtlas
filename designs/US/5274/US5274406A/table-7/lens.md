# US5274406A, first embodiment: slanted projector with a free-form Fresnel mirror

- lens: US5274406A/table-7
- source: US5274406A
- example: Tables 1, 6 and 7, in text.md
- type: projection
- elements: 7
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens of six elements throws the picture of a source (60.96 mm x 45.72 mm) by way of a slanted
mirror onto a screen. The light meets the screen at a slant, which would make the picture a
trapezoid. The mirror is flat, but fine steps on it reflect the light as a free-form mirror would,
and this makes the picture nearly rectangular again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the axis of the lens and angles between the axis, the mirror,
  the screen and the picture source. The shifts, tilts and distances here were calculated from
  them.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The table of the patent has the powers of y down the side (0 to 5) and those
  of z, which is x here, along the top (0, 2, 4, 6).
- The patent gives one index per glass and no wavelength; the d line is assumed.

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 8, diameter 16.
- Aperture: 16 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 22.86), (0, -22.86), (30.48, 0), (30.48,
  22.86), (30.48, -22.86).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 58.1548473 | air | plane parallel to the picture source, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 66.838 | 7.34 | 1.72342 / 38 | surface 1 in the patent |
| 4 | sphere | -351.917 | 0.2 | air | surface 2 in the patent |
| 5 | sphere | 33.209 | 9.7 | 1.72 / 50.4 | surface 3 in the patent |
| 6 | sphere | -118.902 | 2.5 | 1.80518 / 25.4 | surface 4 in the patent |
| 7 | sphere | 26.65 | 6.635 | air | surface 5 in the patent |
| 8 | sphere | infinity | 6.635 | air | stop, plane in the largest air space, taken as the stop |
| 9 | sphere | -27.832 | 2.5 | 1.62004 / 36.3 | surface 6 in the patent |
| 10 | sphere | 189.738 | 9.24 | 1.72 / 50.4 | surface 7 in the patent |
| 11 | sphere | -39.088 | 0.2 | air | surface 8 in the patent |
| 12 | sphere | -212.5 | 5.45 | 1.72342 / 38 | surface 9 in the patent |
| 13 | sphere | -71.903 | 535 | air | surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -152.027958 | mirror | Fresnel surface, flat mirror with fine steps, surface 30 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 15 |
|---|---|
| K | 0 |
| x^0 y^1 | -0.2204215 |
| x^2 y^0 | 3.456492E-04 |
| x^0 y^2 | -2.014338E-05 |
| x^2 y^1 | -4.140868E-07 |
| x^0 y^3 | -8.480239E-07 |
| x^4 y^0 | -8.762931E-10 |
| x^2 y^2 | 9.752885E-11 |
| x^0 y^4 | -1.437622E-09 |
| x^4 y^1 | 3.726633E-13 |
| x^2 y^3 | -7.070849E-13 |
| x^0 y^5 | 1.808839E-12 |
| x^6 y^0 | 5.903261E-15 |
| x^4 y^2 | -1.141500E-14 |
| x^2 y^4 | 4.505814E-15 |
| x^6 y^1 | 3.267286E-19 |
| x^4 y^3 | 6.487415E-17 |
| x^2 y^5 | -3.115170E-17 |
| x^6 y^2 | -1.641747E-19 |
| x^4 y^4 | 1.439923E-19 |
| x^6 y^3 | 3.145868E-22 |
| x^4 y^5 | 6.487523E-25 |
| x^6 y^4 | -2.505265E-25 |
| x^6 y^5 | -2.729554E-27 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.9578282 | 2.485 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 16 | 0 | 152.027958 | 22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the lens | without the mirror | 75 | mm | 2 | printed | text, "projection lenses with a focal distance of 75 mm" (rounded) |
| hx | image height in x | object height x = 30.48 mm | 365.8 | mm | 40 | printed | text, 12 times enlarged (rounded) |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Fresnel surface: the mirror is flat. Light meets it at the plane z = 0 and is reflected as if it
  had the slope of the polynomial at that place.
- The shape and the angles were checked by tracing: with them the width of the picture is the same
  at the top, in the middle and at the bottom within 1.5 %. With a plain flat mirror (table 4 of
  the patent) it changes by a factor of 1.67. Of all choices of the signs of the angles and of the
  polynomial only one gives this.
- The patent calls the focal length 75 mm and the magnification 12. The table gives 76.64 mm and
  about 11. The focus agrees with the printed distances in three arrangements (tables 2, 7 and
  12), so the numbers of the table are right and 75 and 12 are rounded names.
- The patent does not say where the stop is. The middle of the largest air space is taken, with a
  diameter of 16 mm, for which the picture is sharp.
- Only the index is printed. The Abbe numbers are those of common glasses with these indexes (SF6,
  F2 and lanthanum crowns) and a guess.
- Tables 2 and 4 use the same lens with a plain flat mirror, table 12 with a Fresnel mirror whose
  carrier is curved too. They are not listed separately. Tables 3, 5, 9 and 15 use an ideal lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
