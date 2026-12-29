# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.35

- lens: US8279404B2/figure-3
- source: US8279404B2
- example: FIG. 3, tables 3, 3A and 3C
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
light. By Carl Zeiss SMT, from the patent "Projection objective having mirror elements with
reflective coatings". The mirrors are XY polynomials up to order 10, symmetric in x, and each is
shifted and tilted. The patent prints the angle at which the middle ray meets each mirror, which
tests every mirror one by one.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -9.038 of mirror 1
  is a tilt about x of +9.038 here, and so on.

## System

- Object at a distance of 780.487 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 40.07), (52, 40.07), (0, 36.07), (0, 44.07). The size
  of the field is a choice, the patent does not print it.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -6.99 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -651.370 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -538.725 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -458.973 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 954.889 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1713.884 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -788.833 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1822.447 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1037.281 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 309.686 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -306.280 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 406.556 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 351.325 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -5.903672E-01 | 2.073876E+00 | -1.833015E+00 | 3.271462E+00 | 1.890760E+00 | 2.288136E-01 |
| x^2 y^0 | 2.472443E-04 | 6.412975E-04 | 7.597407E-05 | 2.796077E-05 | -5.194312E-04 | 1.242933E-05 |
| x^0 y^2 | 1.860007E-04 | 6.109309E-05 | -2.585312E-05 | -7.188311E-05 | -3.216223E-04 | 5.312795E-05 |
| x^2 y^1 | -3.583286E-08 | -3.071465E-06 | 1.092569E-07 | 1.012955E-07 | 3.020360E-06 | -2.535119E-08 |
| x^0 y^3 | -8.844243E-09 | -3.552973E-06 | -7.253427E-08 | -3.594092E-08 | 1.841453E-06 | -5.500854E-09 |
| x^4 y^0 | 1.244536E-11 | 8.137457E-10 | -3.305282E-11 | -9.180029E-11 | -3.120770E-10 | -1.505816E-10 |
| x^2 y^2 | 4.205964E-11 | 4.214802E-09 | -2.413146E-11 | -7.897645E-11 | 1.723114E-08 | -7.741421E-11 |
| x^0 y^4 | 7.880677E-11 | -2.267546E-08 | -1.619900E-10 | -1.828672E-10 | -1.496597E-09 | -6.454720E-11 |
| x^4 y^1 | -3.805662E-14 | -6.346439E-12 | -1.583112E-14 | 2.866668E-14 | 5.008931E-11 | -1.742178E-14 |
| x^2 y^3 | -2.029523E-13 | -2.541614E-10 | -1.674478E-13 | 2.799446E-13 | 2.596617E-10 | 4.271686E-15 |
| x^0 y^5 | 1.220704E-13 | 1.665324E-10 | -7.087076E-14 | 1.191804E-13 | 3.460656E-11 | 1.015356E-13 |
| x^6 y^0 | -3.312394E-17 | 2.434475E-14 | 5.577328E-17 | -1.391180E-16 | 6.717835E-14 | -9.513669E-16 |
| x^4 y^2 | 4.241990E-17 | -5.674715E-13 | -1.846910E-16 | -4.213298E-16 | 3.645922E-13 | -1.757315E-15 |
| x^2 y^4 | 7.289250E-16 | 1.445006E-12 | -4.864362E-16 | 4.229043E-16 | 1.948906E-12 | -1.108117E-15 |
| x^0 y^6 | -1.932461E-15 | -5.889233E-13 | 2.208996E-19 | 3.372721E-16 | -2.972937E-13 | -5.629275E-16 |
| x^6 y^1 | 1.312317E-19 | -5.559829E-16 | 4.394337E-19 | -2.093226E-18 | 2.264426E-15 | 7.984310E-20 |
| x^4 y^3 | -7.425365E-19 | 3.498226E-15 | -3.102058E-19 | -2.302217E-18 | 6.866200E-15 | 3.285060E-19 |
| x^2 y^5 | -3.017211E-18 | -9.750526E-15 | -5.272924E-19 | 1.016950E-18 | 1.910446E-14 | 8.639175E-19 |
| x^0 y^7 | 7.041988E-18 | -1.193805E-15 | -1.040456E-20 | 1.216081E-19 | -3.171040E-15 | 1.122386E-18 |
| x^8 y^0 | -1.167281E-22 | -2.037245E-19 | -2.161469E-21 | -3.119267E-21 | 1.712789E-18 | -5.553581E-21 |
| x^6 y^2 | -2.908994E-21 | -8.287593E-18 | 8.189808E-22 | -1.751502E-20 | 1.493607E-17 | -1.603818E-20 |
| x^4 y^4 | 4.197769E-22 | -5.375652E-17 | -1.274499E-22 | -1.018042E-20 | 4.780170E-17 | -1.716956E-20 |
| x^2 y^6 | 4.927775E-21 | 0 | -2.073924E-22 | 9.299910E-22 | 1.247675E-16 | -1.068401E-20 |
| x^0 y^8 | -9.565501E-21 | 0 | -5.017162E-23 | -8.283404E-22 | -3.764158E-18 | -4.376413E-21 |
| x^8 y^1 | 7.278748E-25 | 0 | -1.118538E-23 | -2.775571E-23 | 3.460801E-20 | 9.971498E-25 |
| x^6 y^3 | 1.052158E-23 | 0 | 5.116150E-25 | -5.328529E-23 | 1.294494E-19 | 3.651595E-24 |
| x^4 y^5 | 0 | 0 | 1.457517E-25 | -1.988964E-23 | 2.977259E-19 | 1.009834E-23 |
| x^2 y^7 | 0 | 0 | 3.156995E-26 | 6.916310E-25 | 4.647584E-19 | 2.016596E-23 |
| x^0 y^9 | 0 | 0 | -4.348593E-27 | -1.027479E-24 | 7.340789E-20 | 1.110871E-23 |
| x^10 y^0 | 0 | 0 | -3.950695E-27 | -1.384689E-26 | 0 | -5.360850E-26 |
| x^8 y^2 | 0 | 0 | -1.366279E-26 | -5.441218E-26 | 0 | -2.218167E-25 |
| x^6 y^4 | 0 | 0 | 0 | -5.626818E-26 | 0 | -3.417889E-25 |
| x^4 y^6 | 0 | 0 | 0 | -1.607444E-26 | 0 | -2.595410E-25 |
| x^2 y^8 | 0 | 0 | 0 | 8.146110E-29 | 0 | -1.130081E-25 |
| x^0 y^10 | 0 | 0 | 0 | -8.501369E-28 | 0 | -3.760797E-26 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -142.443 | 9.038 | 0 | 0 | decenter first |
| 3 | 0 | 142.443 | -9.038 | 0 | 0 | tilts first |
| 4 | 0 | -93.914 | 14.602 | 0 | 0 | decenter first |
| 6 | 0 | 93.914 | -14.602 | 0 | 0 | tilts first |
| 7 | 0 | 42.888 | -1.511 | 0 | 0 | decenter first |
| 9 | 0 | -42.888 | 1.511 | 0 | 0 | tilts first |
| 10 | 0 | -6.282 | 3.471 | 0 | 0 | decenter first |
| 12 | 0 | 6.282 | -3.471 | 0 | 0 | tilts first |
| 13 | 0 | -4.405 | 7.366 | 0 | 0 | decenter first |
| 15 | 0 | 4.405 | -7.366 | 0 | 0 | tilts first |
| 16 | 0 | -11.420 | 2.186 | 0 | 0 | decenter first |
| 18 | 0 | 11.420 | -2.186 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.35 |  | 0.004 | printed | text |
| len | distance between mask and wafer | along z | 1490 | mm | 1 | printed | text |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 3.69 | deg | 0.1 | printed | table 3C |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 10.09 | deg | 0.1 | printed | table 3C |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 6.48 | deg | 0.1 | printed | table 3C |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 10.00 | deg | 0.1 | printed | table 3C |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 13.73 | deg | 0.1 | printed | table 3C |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 7.14 | deg | 0.1 | printed | table 3C |

## Printed but not compared

- The path of the light of 4758 mm (a trace gives 4766 mm), the largest angles of incidence, table
  3C, and the error of the wavefront of 0.03 wavelengths. Coatings: tables 3D and 3E.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 3.3 um (rms) in the middle of the field, and within 3.3 um at its edges and corners. At the
  wafer that is 0.81 um and 0.82 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field is not printed. At y = 22.16 at the wafer all six printed angles of
  incidence come out within 0.02 deg.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- Three numbers of mirror 6 are garbled in the text of the patent office (X2Y2, X10 and X8Y2). They
  were read on the printed page.
