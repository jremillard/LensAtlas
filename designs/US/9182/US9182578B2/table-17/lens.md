# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for a field like a bow tie

- lens: US9182578B2/table-17
- source: US9182578B2
- example: tables 17 and 18 and 19
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and illumination optical system".
The mirrors are XY polynomials up to order 10, symmetric in x. Each mirror is shifted and tilted.
This is the system in figure 28.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -0.205 of mirror 1
  is a tilt about x of +0.205 here, and so on.

## System

- Object at a distance of 730.511 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 46.13). The field of the patent is a field like a bow
  tie, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -9.18 deg.
- Stop: surface 5, mirror 2. The first pupil lies there, and the text says that the mirror can also
  be the stop. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -4378.919 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -492.706 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 1125.078 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 567.277 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 323.654 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -216.514 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 505.945 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 847.498 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 465.667 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -404.754 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 506.154 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 463.427 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 3.677632E+00 | -7.282053E-01 | -4.059289E-02 | 6.097818E+00 | 9.271668E-02 |
| x^2 y^0 | -3.293835E-05 | -7.895117E-06 | -4.374353E-05 | -2.084891E-06 | 2.619618E-05 | 4.498704E-06 |
| x^0 y^2 | 0 | 0 | 0 | 0 | -6.467741E-05 | 0 |
| x^2 y^1 | 1.135340E-07 | -1.730152E-08 | -6.895159E-08 | 1.022569E-07 | 1.094407E-07 | -4.824164E-09 |
| x^0 y^3 | 9.197554E-08 | -2.016731E-09 | 3.666814E-07 | 5.190220E-09 | -4.414676E-08 | -4.353054E-09 |
| x^4 y^0 | 5.872584E-10 | -4.290121E-10 | 2.546976E-10 | -8.759823E-11 | -1.879364E-09 | -3.239401E-12 |
| x^2 y^2 | 1.022996E-09 | -8.298546E-10 | -1.410098E-09 | 7.809798E-10 | -4.757371E-09 | -1.902901E-11 |
| x^0 y^4 | 4.769368E-10 | -3.777206E-10 | -2.307227E-09 | -5.712408E-11 | -2.566209E-09 | -1.346338E-11 |
| x^4 y^1 | -2.308933E-12 | 5.584879E-15 | -4.571033E-12 | -7.564145E-13 | -5.675126E-12 | -1.691016E-14 |
| x^2 y^3 | -3.706470E-12 | -3.373519E-13 | -3.002060E-11 | 3.296445E-12 | -5.903687E-12 | -3.926964E-14 |
| x^0 y^5 | -1.293035E-12 | -2.252860E-13 | -2.904087E-11 | 3.438049E-13 | -1.200714E-11 | -2.836403E-14 |
| x^6 y^0 | -4.199793E-15 | -7.567000E-16 | -2.644180E-15 | -2.715388E-16 | 1.018805E-13 | 2.622980E-17 |
| x^4 y^2 | -7.124537E-15 | -2.367769E-15 | -4.149095E-14 | -4.898353E-15 | 1.867911E-13 | 4.305691E-17 |
| x^2 y^4 | -4.464560E-15 | -2.109013E-15 | -2.211221E-13 | 5.377965E-15 | 5.757448E-14 | 4.670080E-18 |
| x^0 y^6 | -9.413155E-16 | -1.896045E-16 | -5.094045E-14 | 4.558096E-16 | -6.039224E-13 | -1.066849E-18 |
| x^6 y^1 | 2.028711E-17 | -3.148746E-18 | -1.362227E-16 | -1.097976E-18 | 4.311388E-16 | -7.272559E-20 |
| x^4 y^3 | 2.507267E-17 | -4.408523E-18 | -4.277810E-16 | -1.354058E-17 | 1.582705E-16 | -2.270566E-19 |
| x^2 y^5 | 1.668452E-17 | -2.243194E-18 | -1.021933E-15 | 1.531083E-18 | -2.206592E-16 | -3.005298E-19 |
| x^0 y^7 | -7.783709E-17 | -2.189776E-18 | 2.573714E-16 | -2.478659E-18 | -1.413471E-14 | -1.096138E-19 |
| x^8 y^0 | 1.626399E-20 | 1.831322E-21 | 2.546846E-20 | -7.223363E-23 | -1.064913E-19 | 2.706514E-22 |
| x^6 y^2 | 4.858536E-21 | 1.606335E-20 | -6.354332E-19 | -2.521450E-21 | 3.637394E-19 | 6.859594E-22 |
| x^4 y^4 | 1.892074E-20 | 8.209055E-21 | -1.318863E-18 | -1.641141E-20 | -2.463787E-18 | 6.004426E-22 |
| x^2 y^6 | -9.251435E-22 | -4.917083E-21 | -1.930060E-18 | -6.014446E-21 | -1.900885E-18 | 1.268922E-22 |
| x^0 y^8 | 1.037002E-18 | -2.217649E-20 | 6.771334E-20 | -7.345164E-21 | -1.728967E-16 | 5.979031E-23 |
| x^0 y^9 | -5.863713E-21 | 2.299529E-22 | -7.694380E-21 | -3.570715E-24 | -1.139165E-18 | -5.778208E-25 |
| x^0 y^10 | 1.298102E-23 | -6.593895E-25 | -1.971388E-23 | 8.150943E-28 | -3.139727E-21 | 6.288318E-28 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -117.837 | 0.205 | 0 | 0 | decenter first |
| 3 | 0 | 117.837 | -0.205 | 0 | 0 | tilts first |
| 4 | 0 | -196.401 | 0.081 | 0 | 0 | decenter first |
| 6 | 0 | 196.401 | -0.081 | 0 | 0 | tilts first |
| 7 | 0 | -186.764 | -0.447 | 0 | 0 | decenter first |
| 9 | 0 | 186.764 | 0.447 | 0 | 0 | tilts first |
| 10 | 0 | -194.807 | -1.234 | 0 | 0 | decenter first |
| 12 | 0 | 194.807 | 1.234 | 0 | 0 | tilts first |
| 13 | 0 | -192.592 | 1.304 | 0 | 0 | decenter first |
| 15 | 0 | 192.592 | -1.304 | 0 | 0 | tilts first |
| 16 | 0 | -194.384 | 0.357 | 0 | 0 | decenter first |
| 18 | 0 | 194.384 | -0.357 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots over the field: the patent does not give it for this design. The wavefront
  and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.51 um (rms) in the middle of the field. At the wafer that is 0.13 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
