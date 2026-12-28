# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.35, telecentric at the mask, second design

- lens: US9482961B2/figure-11
- source: US9482961B2
- example: FIG. 11, tables 2A and 2B
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.35
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Microlithography projection optical system, tool and
method of production". The mirrors are XY polynomials up to order 7, symmetric in x, and each is
shifted and tilted. The middle rays of all points of the mask are parallel (within 0.1 deg). The
patent prints the angle at which the middle ray meets each mirror, which tests every mirror one by
one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors, so it
  changes nothing.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -7.782 of mirror 1
  is a tilt about x of +7.782 here, and so on.

## System

- Object at a distance of 836.375 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 39.69), (52, 39.69), (0, 35.69), (0, 43.69).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -7 deg.
- Stop: the patent puts it at mirror 2, surface 5. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -614.878 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -397.397 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -383.358 | 0 | mirror | mirror 2, stop here |
| 6 | coordinate break |  | 655.992 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1204.989 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -659.631 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1885.915 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 909.840 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 302.954 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -308.805 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 403.492 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 348.850 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -6.673329E-01 | -2.825442E-01 | -1.843864E+00 | 2.076932E+00 | 3.340547E+00 | 1.990979E-01 |
| x^0 y^1 | -5.045837E-02 | 2.263660E-01 | -1.277806E-01 | -3.310548E-02 | -1.935522E-01 | 1.783092E-02 |
| x^2 y^0 | 1.827144E-04 | 1.686990E-04 | 9.963384E-05 | 5.203052E-05 | -3.849892E-04 | 3.792405E-05 |
| x^0 y^2 | 1.737812E-04 | 2.093994E-04 | -1.747764E-05 | -7.184095E-05 | -3.329705E-04 | 1.662759E-05 |
| x^2 y^1 | 4.765150E-08 | -1.595967E-06 | -5.515151E-08 | -8.752119E-10 | 1.213426E-06 | 5.552151E-08 |
| x^0 y^3 | 5.091508E-08 | -1.231538E-06 | -1.294839E-07 | -1.939381E-07 | 1.502735E-06 | 9.165146E-08 |
| x^4 y^0 | -4.718889E-11 | -6.941238E-09 | -7.002011E-11 | -5.996832E-11 | -2.342602E-09 | 9.552648E-12 |
| x^2 y^2 | -4.340357E-11 | -7.827867E-09 | -1.801185E-10 | -7.139217E-11 | -1.234047E-08 | -1.611525E-10 |
| x^0 y^4 | 1.234053E-10 | -3.130174E-09 | -7.281275E-11 | -1.598859E-10 | -1.206604E-08 | -1.662004E-10 |
| x^4 y^1 | 1.205203E-13 | -6.495768E-11 | -3.614883E-14 | -4.344276E-14 | 2.268270E-11 | 2.930397E-13 |
| x^2 y^3 | 2.259661E-13 | -4.304439E-11 | -1.048629E-13 | -7.811421E-16 | 2.977954E-11 | 8.493936E-13 |
| x^0 y^5 | -5.198478E-13 | -1.485266E-11 | 5.022687E-15 | -1.422459E-14 | -1.556209E-11 | 4.051187E-13 |
| x^6 y^0 | -1.306395E-16 | -4.159695E-14 | 0 | -3.767576E-17 | 1.374773E-14 | -9.890588E-17 |
| x^4 y^2 | 8.838986E-17 | 1.462867E-14 | 0 | -1.369883E-16 | -3.320990E-13 | -1.312584E-15 |
| x^2 y^4 | -1.745854E-16 | 4.353978E-13 | 0 | -7.920443E-17 | -1.008910E-13 | -2.069868E-15 |
| x^0 y^6 | 1.020155E-15 | -1.927189E-13 | 0 | -3.431888E-17 | -9.148646E-14 | -6.650861E-16 |
| x^6 y^1 | 1.090627E-19 | 0 | 0 | 0 | 0 | 1.607288E-18 |
| x^4 y^3 | -4.158749E-19 | 0 | 0 | 0 | 0 | 4.652411E-18 |
| x^2 y^5 | -1.758731E-18 | 0 | 0 | 0 | 0 | 4.087290E-18 |
| x^0 y^7 | -3.081679E-18 | 0 | 0 | 0 | 0 | 9.802736E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -118.847 | 7.782 | 0 | 0 | decenter first |
| 3 | 0 | 118.847 | -7.782 | 0 | 0 | tilts first |
| 4 | 0 | -100.000 | -7.388 | 0 | 0 | decenter first |
| 6 | 0 | 100.000 | 7.388 | 0 | 0 | tilts first |
| 7 | 0 | 100.000 | -1.406 | 0 | 0 | decenter first |
| 9 | 0 | -100.000 | 1.406 | 0 | 0 | tilts first |
| 10 | 0 | 24.472 | 2.140 | 0 | 0 | decenter first |
| 12 | 0 | -24.472 | -2.140 | 0 | 0 | tilts first |
| 13 | 0 | -11.760 | 8.177 | 0 | 0 | decenter first |
| 15 | 0 | 11.760 | -8.177 | 0 | 0 | tilts first |
| 16 | 0 | -37.772 | -6.989 | 0 | 0 | decenter first |
| 18 | 0 | 37.772 | 6.989 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.35 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 7 | deg | 0.1 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 0 | mm | 1 | printed | text |
| len | distance between mask and wafer | along z | 1385 | mm | 1 | printed | text, tracklength |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 6.13 | deg | 0.1 | printed | text, for the central field point |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 10.61 | deg | 0.1 | printed | text, for the central field point |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 8.65 | deg | 0.1 | printed | text, for the central field point |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 8.26 | deg | 0.1 | printed | text, for the central field point |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 14.22 | deg | 0.1 | printed | text, for the central field point |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 5.23 | deg | 0.1 | printed | text, for the central field point |

## Printed but not compared

- The path of the light of 4162 mm and the largest angles of incidence: see text.md. The error of
  the wavefront, where the patent gives it.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 4.5 um (rms) in the middle of the field, and within 4.6 um at its edges and corners. At the
  wafer that is 1.1 um and 1.2 um. The magnification comes out as 1/4.000 in x and 1/4.001 in y.
- The place of the field is not printed. At y = 39.92 at the wafer all six printed angles of
  incidence come out within 0.05 deg, and the printed object-image shift too.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
