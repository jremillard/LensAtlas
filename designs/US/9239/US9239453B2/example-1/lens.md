# Freeform prism for a headset, one element, 15 mm, f/1.9

- lens: US9239453B2/example-1
- source: US9239453B2
- example: first design, tables 1, 4, 5 and 8
- type: headset eyepiece
- elements: 1
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: 1.875
- half_field_deg: 26.75
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a see-through headset, by the University of Arizona and others, from the patent
"Optical see-through free-form head-mounted display". One wedge-shaped piece of acrylic does all the
work. Traced from the eye to the display, the light goes in through the first surface, is reflected
at the second, is totally reflected at the first, and goes out through the third. All three are XY
polynomials up to order 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1, the exit pupil at the eye.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (22.5, 0), (0, 16), (0, -16), (22.5, 16), (22.5,
  -16).
- Wavelengths: 0.4861, 0.5461, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18.25 | air | stop, exit pupil |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -3507.47970046 | 0 | 1.492 / 57.2 | entry, surface 1 in the patent |
| 4 | coordinate break |  | 6.09 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -25.5803392378 | 0 | mirror | reflection, surface 2 in the patent |
| 7 | coordinate break |  | -6.09 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -3507.47970046 | 0 | mirror | total reflection, surface 1 in the patent |
| 10 | coordinate break |  | 1.153 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | -21.0516392712 | 0 | air | exit, surface 3 in the patent |
| 13 | coordinate break |  | 4.869 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image, the display |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | -4.554727019060E-02 |  | -4.554727019060E-02 | -3.713820097050E-01 |
| x^2 y^0 | -9.529768572360E-03 | 3.799883836350E-03 | -9.529768572360E-03 | -7.602734138830E-03 |
| x^0 y^2 | 8.880680850880E-04 | 8.811637430275E-03 | 8.880680850880E-04 | -1.328060538820E-02 |
| x^2 y^1 | -2.274693243620E-04 | -4.120156490413E-05 | -2.274693243620E-04 | -6.162600900670E-04 |
| x^0 y^3 | -2.250128361500E-05 | -1.162523138271E-04 | -2.250128361500E-05 | 2.698297276700E-03 |
| x^4 y^0 | 1.363374558440E-05 | 8.274939784188E-06 | 1.363374558440E-05 | -1.036808360720E-05 |
| x^2 y^2 | -3.835587301810E-05 | 1.217474597638E-05 | -3.835587301810E-05 | 6.395534320820E-04 |
| x^0 y^4 | -8.630487450540E-06 | 1.240101301250E-05 | -8.630487450540E-06 | 5.348289994560E-04 |
| x^4 y^1 | -1.985502857350E-07 | -3.848552333625E-08 | -1.985502857350E-07 | -7.243323994940E-06 |
| x^2 y^3 | 1.202547290150E-06 | 4.252351660938E-07 | 1.202547290150E-06 | -2.631914617550E-05 |
| x^0 y^5 | -2.259740420160E-07 | -1.854520775606E-08 | -2.259740420160E-07 | -1.207571795570E-04 |
| x^6 y^0 | -2.190859953400E-08 | -7.328932049703E-10 | -2.190859953400E-08 | 6.925182707110E-08 |
| x^4 y^2 | -1.532516744660E-09 | 3.774337431125E-08 | -1.532516744660E-09 | -4.354972387950E-06 |
| x^2 y^4 | 2.361733529370E-08 | -9.746364392781E-08 | 2.361733529370E-08 | -5.469927852330E-06 |
| x^0 y^6 | 1.116521684700E-08 | -2.777925130281E-08 | 1.116521684700E-08 | -1.348379393160E-05 |
| x^6 y^1 | 6.000609985730E-20 | -9.790340156094E-10 | 6.000609985730E-20 |  |
| x^4 y^3 | -5.043712711540E-20 | 1.456155907344E-10 | -5.043712711540E-20 |  |
| x^2 y^5 | -5.117716418980E-20 | 6.072571241477E-09 | -5.117716418980E-20 |  |
| x^0 y^7 | -8.492659970480E-18 | 9.635155206406E-10 | -8.492659970480E-18 |  |
| x^8 y^0 | 7.666995972280E-11 | 1.071711944156E-10 | 7.666995972280E-11 |  |
| x^6 y^2 | -7.767376892480E-11 |  | -7.767376892480E-11 |  |
| x^4 y^4 | 2.950846077350E-11 |  | 2.950846077350E-11 |  |
| x^2 y^6 | -4.982363079300E-12 |  | -4.982363079300E-12 |  |
| x^0 y^8 | 3.154691021580E-13 |  | 3.154691021580E-13 |  |
| x^8 y^1 | -1.654239598390E-22 |  | -1.654239598390E-22 |  |
| x^6 y^3 | 1.373514352470E-22 |  | 1.373514352470E-22 |  |
| x^4 y^5 | 3.089957605530E-22 |  | 3.089957605530E-22 |  |
| x^2 y^7 | 7.625247748780E-22 |  | 7.625247748780E-22 |  |
| x^0 y^9 | -3.658104101010E-20 |  | -3.658104101010E-20 |  |
| x^10 y^0 | -5.304042934200E-14 |  | -5.304042934200E-14 |  |
| x^8 y^2 | -2.253404112780E-13 |  | -2.253404112780E-13 |  |
| x^6 y^4 | -3.829417935900E-13 |  | -3.829417935900E-13 |  |
| x^4 y^6 | -3.253841807830E-13 |  | -3.253841807830E-13 |  |
| x^2 y^8 | -1.382388481590E-13 |  | -1.382388481590E-13 |  |
| x^0 y^10 | -2.349220379980E-14 |  | -2.349220379980E-14 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.305 | -1.7942 | 0 | 0 | decenter first |
| 4 | 0 | -0.305 | 1.7942 | 0 | 0 | tilts first |
| 5 | 0 | 0 | 23.08 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -23.08 | 0 | 0 | tilts first |
| 8 | 0 | 0.305 | -1.7942 | 0 | 0 | decenter first |
| 10 | 0 | -0.305 | 1.7942 | 0 | 0 | tilts first |
| 11 | 0 | 15.534 | -53.4547 | 0 | 0 | decenter first |
| 13 | 0 | -15.534 | 53.4547 | 0 | 0 | tilts first |
| 14 | 0 | 17.101 | -54.1888 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| t1 | angle of incidence at surface 9 (total reflection) | field (0, 16), ray through (0, -4) in the stop | 59.13 | deg | 0.03 | printed | text about FIG. 9A |
| t2 | angle of incidence at surface 9 (total reflection) | field (0, 0), ray through (0, -4) in the stop | 61.66 | deg | 0.03 | printed | text about FIG. 9A |
| t3 | angle of incidence at surface 9 (total reflection) | field (0, 0), ray through (0, 4) in the stop | 42.2 | deg | 0.06 | printed | text about FIG. 9A |
| t4 | angle of incidence at surface 9 (total reflection) | field (0, -16), ray through (0, -4) in the stop | 65.02 | deg | 0.03 | printed | text about FIG. 9A |
| t5 | angle of incidence at surface 9 (total reflection) | field (0, -16), ray through (0, 4) in the stop | 46.70 | deg | 0.03 | printed | text about FIG. 9A |
| r1 | angle of refraction at surface 3, inside the prism | field (0, 16), ray through (0, -4) in the stop | 7.8 | deg | 0.06 | printed | text about FIG. 9C |
| r2 | angle of refraction at surface 3, inside the prism | field (0, 0), ray through (0, -4) in the stop | 3.15 | deg | 0.02 | printed | text about FIG. 9C |
| r3 | angle of refraction at surface 3, inside the prism | field (0, 0), ray through (0, 4) in the stop | 2.84 | deg | 0.02 | printed | text about FIG. 9C |
| r4 | angle of refraction at surface 3, inside the prism | field (0, -16), ray through (0, -4) in the stop | 13.7 | deg | 0.06 | printed | text about FIG. 9C |
| r5 | angle of refraction at surface 3, inside the prism | field (0, -16), ray through (0, 4) in the stop | 13.6 | deg | 0.06 | printed | text about FIG. 9C |

## Printed but not compared

- MTF and distortion plots of the prism. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The angles inside the prism that the text gives come out to the last digit, for all three
  fields. The whole field is sharp to 0.02 to 0.1 mm at the full pupil of 8 mm, and it fills the
  display of 12.7 x 9.0 mm.
- The patent gives the place and tilt of each surface in axes with the exit pupil as their origin. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here. Each
  surface stands between two coordinate breaks, and the second one undoes the first.
- The light meets surface 1 of the patent twice. So it is in the table twice, as surface 3 and
  surface 9.
- The patent prints curvatures, not radii: -0.000285105 (surface 1), -0.039092523 (surface 2),
  -0.047502239 (surface 3). The radii here are 1 / curvature, with 12 digits.
- Coefficients that are printed as zero are left out.
- The design uses the light of four colors, 486.1, 546.1, 587.6 and 656.3 nm.
- The patent also gives an additional lens that makes the view of the outside straight. It is not in
  this file; its numbers are in [text.md](../text.md) (surface 4).
- The text also gives 42.98 and 7.0 deg for the top of the pupil in the top field. There the pupil
  is cut off by 15%, so these belong to a lower point of the pupil, which is not given. 42.98 deg
  fits y = 2.8 mm, but 7.0 deg does not fit the same point.
- US10416452B2 and US11300790B2 have the same tables.
- The patent prints a focal length of 15 mm. The numbers give 16.3 mm in y and 16.6 mm in x near the
  axis. So 15 mm is a round number, and it is not in the table of the expected results.
