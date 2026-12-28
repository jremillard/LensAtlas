# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x smaller in x, 8x smaller in y, NA 0.65

- lens: US10007187B2/figure-8
- source: US10007187B2
- example: FIG. 8 and 9, tables 13 to 17
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.65
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer with extreme ultraviolet light. The picture is
four times smaller in x and eight times smaller in y, which lets light with a high numerical
aperture meet the mask at a small angle. By Carl Zeiss SMT, from the patent "Imaging optical
system". The mirrors are XY polynomials up to order 8, symmetric in x, and each is shifted and
tilted. The last mirror has a hole for the light, so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  x and y divided by the normalization radius r_norm first. The patent prints X2Y3 for x^2 y^3.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" 4.164 of mirror 8 is
  a tilt about x of -4.164 here, and so on.

## System

- Object at a distance of 845.498 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.65.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1).
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -876.024 | 0 | mirror | mirror 8 |
| 3 | coordinate break |  | -795.498 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -180.463 | 0 | mirror | mirror 7 |
| 6 | coordinate break |  | 1850.000 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1124.587 | 0 | mirror | mirror 6 |
| 9 | coordinate break |  | -954.502 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -488.461 | 0 | mirror | mirror 5 |
| 12 | coordinate break |  | 539.347 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -385.935 | 0 | mirror | mirror 4 |
| 15 | coordinate break |  | -268.946 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | -899.608 | 0 | mirror | mirror 3 |
| 18 | coordinate break |  | 563.864 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | -1862.135 | 0 | mirror | mirror 2 |
| 21 | coordinate break |  | -962.532 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | -5181.887 | 0 | mirror | mirror 1 |
| 24 | coordinate break |  | 1182.769 |  |  |
| 25 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 4.270420E+02 | 8.460702E+01 | 3.587547E+02 | 1.359154E+02 | 7.497396E+01 | 2.029987E+02 | 2.738127E+02 | 2.966746E+02 |
| x^2 y^0 | 3.488069E+00 | 1.173931E+01 | 2.308119E+01 | 1.973785E+01 | 7.762408E+00 | 0 | 0 | 2.415351E+01 |
| x^0 y^2 | 2.635738E+00 | 1.010579E+01 | 9.438034E+00 | 5.768532E+00 | 5.991623E+00 | 2.100665E+01 | 1.742497E+01 | 2.450758E+01 |
| x^2 y^1 | -3.059528E-01 | -2.733318E-01 | -2.266607E+00 | -2.615013E+00 | -9.407982E-01 | -1.845560E+01 | 0 | 2.857360E+00 |
| x^0 y^3 | 4.818868E-03 | 6.423471E-01 | 4.511519E-01 | 3.223897E+00 | 7.990315E-02 | 1.826735E+00 | 0 | -8.203766E-01 |
| x^4 y^0 | 1.179868E-01 | 5.618198E-01 | 1.276169E+00 | 3.423570E-01 | 2.084759E-01 | 0 | 0 | -1.195250E-01 |
| x^2 y^2 | 3.744431E-01 | 9.722072E-01 | 1.994073E+00 | 1.253707E+00 | 2.343824E-01 | 0 | 0 | 9.400506E-02 |
| x^0 y^4 | 1.874806E-01 | 5.624878E-01 | 9.258956E-01 | 1.143661E+00 | 6.849174E-02 | 0 | 0 | 1.027239E-01 |
| x^4 y^1 | 4.142568E-03 | 7.747318E-03 | -2.207925E-01 | 2.696457E-02 | -3.590847E-02 | 0 | 0 | 5.178501E-02 |
| x^2 y^3 | -2.457062E-02 | 2.657340E-02 | -4.677376E-02 | 1.053608E-01 | -1.676285E-02 | 0 | 0 | 5.698284E-02 |
| x^0 y^5 | -1.021381E-02 | -2.031996E-02 | 3.450492E-01 | 1.716687E+00 | 1.244977E-03 | 0 | 0 | 2.110062E-01 |
| x^6 y^0 | 1.995975E-02 | 5.531407E-02 | 1.199126E-01 | 1.472679E-02 | 7.609826E-04 | 0 | 0 | 1.852743E-03 |
| x^4 y^2 | 4.538384E-02 | 1.603998E-01 | 2.637967E-01 | 4.745154E-02 | 1.642005E-02 | 0 | 0 | -5.347458E-02 |
| x^2 y^4 | 5.093101E-02 | 1.653739E-01 | 3.269947E-01 | 4.959237E-01 | 6.253616E-03 | 0 | 0 | -2.587706E-01 |
| x^0 y^6 | 1.573648E-02 | 6.733509E-02 | -1.107783E-01 | -1.594589E+00 | 1.353703E-03 | 0 | 0 | 1.608009E-01 |
| x^6 y^1 | -4.813461E-03 | 1.089425E-03 | -8.010947E-02 | -1.168696E-04 | -2.568254E-03 | 0 | 0 | 5.587846E-04 |
| x^4 y^3 | -6.317680E-03 | -3.797390E-03 | -4.398398E-03 | 1.681727E-02 | -4.755388E-03 | 0 | 0 | 5.397733E-02 |
| x^2 y^5 | -4.665516E-03 | -6.378254E-03 | 1.634222E-02 | -8.741752E-01 | -6.793506E-04 | 0 | 0 | -2.400347E-01 |
| x^0 y^7 | -1.452902E-03 | 1.323361E-03 | -8.378471E-01 | -2.083305E-01 | -1.374859E-05 | 0 | 0 | 2.641466E-01 |
| x^8 y^0 | 2.243101E-03 | 8.933777E-03 | -9.452801E-03 | 8.039655E-04 | 2.488086E-04 | 0 | 0 | 5.593305E-04 |
| x^6 y^2 | 1.043837E-02 | 3.095089E-02 | 9.332196E-02 | 5.834641E-03 | 1.255585E-03 | 0 | 0 | 6.244473E-03 |
| x^4 y^4 | 1.610588E-02 | 4.686597E-02 | 1.032458E-01 | -1.262475E-01 | 1.194473E-03 | 0 | 0 | 1.145315E-01 |
| x^2 y^6 | 1.112924E-02 | 3.372176E-02 | -1.634446E-01 | -2.791598E-01 | 3.001214E-04 | 0 | 0 | 8.712058E-02 |
| x^0 y^8 | 2.847098E-03 | 9.333073E-03 | -6.596064E-01 | 3.828685E-01 | 5.813757E-05 | 0 | 0 | 6.570255E-01 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -4.164 | 0 | 0 | decenter first |
| 3 | 0 | 0 | 4.164 | 0 | 0 | tilts first |
| 4 | 0 | -116.456 | -8.327 | 0 | 0 | decenter first |
| 6 | 0 | 116.456 | 8.327 | 0 | 0 | tilts first |
| 7 | 0 | 154.238 | -3.019 | 0 | 0 | decenter first |
| 9 | 0 | -154.238 | 3.019 | 0 | 0 | tilts first |
| 10 | 0 | 192.354 | -9.973 | 0 | 0 | decenter first |
| 12 | 0 | -192.354 | 9.973 | 0 | 0 | tilts first |
| 13 | 0 | 412.808 | 2.768 | 0 | 0 | decenter first |
| 15 | 0 | -412.808 | -2.768 | 0 | 0 | tilts first |
| 16 | 0 | 554.416 | 2.829 | 0 | 0 | decenter first |
| 18 | 0 | -554.416 | -2.829 | 0 | 0 | tilts first |
| 19 | 0 | 783.491 | -8.552 | 0 | 0 | decenter first |
| 21 | 0 | -783.491 | 8.552 | 0 | 0 | tilts first |
| 22 | 0 | 867.803 | -0.503 | 0 | 0 | decenter first |
| 24 | 0 | -867.803 | 0.503 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | text |
| my | magnification | y | 8 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask | x | 0.1625 |  | 0.001 | printed | calculated from the printed values at the wafer |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | sum of the printed distances |

## Printed but not compared

- The wavefront, where the patent gives it: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 6.9 um (rms) in the middle of the field, and within 9.1 um at its edges and corners. At the
  wafer that is 1.7 um and 2.3 um. The magnification comes out as 1/4.000 in x and 1/8.001 in y.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
