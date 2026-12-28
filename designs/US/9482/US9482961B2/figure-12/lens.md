# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.35, telecentric at the mask, third design

- lens: US9482961B2/figure-12
- source: US9482961B2
- example: FIG. 12, tables 3A and 3B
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
method of production". The mirrors are XY polynomials up to order 3, symmetric in x, and each is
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -11.492 of mirror 1
  is a tilt about x of +11.492 here, and so on.

## System

- Object at a distance of 946.404 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 120.48), (52, 120.48), (0, 116.48), (0, 124.48).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -6.97 deg.
- Stop: the patent puts it at mirror 2, surface 5. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -605.890 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -364.901 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -368.417 | 0 | mirror | mirror 2, stop here |
| 6 | coordinate break |  | 626.468 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1202.217 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -556.441 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1949.768 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 808.432 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 276.499 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -313.562 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 401.291 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 353.600 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -5.95606E-01 | -1.82166E+00 | -5.82444E-01 | -2.38948E+00 | 3.35329E+00 | 1.67263E-01 |
| x^0 y^1 | 1.96214E-02 | 1.05243E-01 | -1.91165E-01 | -6.23536E-02 | -4.99892E-02 | 1.30034E-02 |
| x^2 y^0 | 1.71425E-04 | 1.61788E-04 | 8.52106E-05 | 7.49004E-05 | -2.48914E-04 | 3.88103E-05 |
| x^0 y^2 | 1.59322E-04 | 1.15506E-04 | -1.78602E-05 | -9.20778E-05 | -2.00659E-04 | 4.01025E-05 |
| x^2 y^1 | 3.03035E-08 | -8.08249E-07 | -6.98999E-08 | -6.74632E-08 | 7.56105E-07 | 5.29501E-09 |
| x^0 y^3 | 2.86899E-08 | -3.26183E-07 | -9.54345E-08 | -1.51650E-07 | 2.54367E-07 | 8.86827E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -200.000 | 11.492 | 0 | 0 | decenter first |
| 3 | 0 | 200.000 | -11.492 | 0 | 0 | tilts first |
| 4 | 0 | -82.208 | -6.153 | 0 | 0 | decenter first |
| 6 | 0 | 82.208 | 6.153 | 0 | 0 | tilts first |
| 7 | 0 | 200.000 | -4.904 | 0 | 0 | decenter first |
| 9 | 0 | -200.000 | 4.904 | 0 | 0 | tilts first |
| 10 | 0 | 44.996 | 0.617 | 0 | 0 | decenter first |
| 12 | 0 | -44.996 | -0.617 | 0 | 0 | tilts first |
| 13 | 0 | -23.759 | 3.814 | 0 | 0 | decenter first |
| 15 | 0 | 23.759 | -3.814 | 0 | 0 | tilts first |
| 16 | 0 | -73.032 | -7.081 | 0 | 0 | decenter first |
| 18 | 0 | 73.032 | 7.081 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.35 |  | 0.004 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 7 | deg | 0.1 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 119 | mm | 1 | printed | text |
| len | distance between mask and wafer | along z | 1500 | mm | 1 | printed | text, tracklength |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 9.66 | deg | 0.1 | printed | text, for the central field point |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 12.15 | deg | 0.1 | printed | text, for the central field point |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 9.10 | deg | 0.1 | printed | text, for the central field point |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 5.45 | deg | 0.1 | printed | text, for the central field point |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 13.31 | deg | 0.1 | printed | text, for the central field point |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 4.60 | deg | 0.1 | printed | text, for the central field point |

## Printed but not compared

- The path of the light of 4093 mm and the largest angles of incidence: see text.md. The error of
  the wavefront, where the patent gives it.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 3.3 um (rms) in the middle of the field, and within 4 um at its edges and corners. At the
  wafer that is 0.82 um and 1 um. The magnification comes out as 1/4.000 in x and 1/4.001 in y.
- The place of the field is not printed. At y = 1.5 at the wafer all six printed angles of incidence
  come out within 0.12 deg, and the printed object-image shift too.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
