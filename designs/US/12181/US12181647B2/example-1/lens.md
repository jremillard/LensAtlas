# Zoom lens with two sliding freeform lenses, 15 elements, 4.6 to 83 mm, f/2.1 to f/3.9

- lens: US12181647B2/example-1
- source: US12181647B2
- example: example 1, tables 1 to 5
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6321, 19.6052, 82.9637
- f_number: 2.0599, 3.7166, 3.9104
- half_field_deg: 2.5 to 37.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a range of 18 times for video cameras by Sony, from the patent "Variable focal
distance lens system and imaging device". Two thin freeform lenses near the stop, XY polynomials up
to order 9, slide in opposite directions across the axis and change their power. Four other groups move along the axis. The printed focal lengths in x and y test the freeform terms.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 21, diameter 8.9044 in position 1; the table has the others.
- Fields, field angle in deg as (x, y): (0, 0), (33.90, 20.71), (33.90, -20.71).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 39, plane.

| position | focal length in y (mm) | F-number in y | d5 | d12 | d21 | d26 | d28 | d30 | y13 | y17 | stop diameter |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6321 | 2.0599 | 0.8456 | 24.6551 | 8.0427 | 3.3173 | 2.9113 | 3.5125 | 7.1975 | -7.2345 | 8.9044 |
| 2 | 19.6052 | 3.7166 | 14.7589 | 10.7418 | 2.7150 | 3.1713 | 5.8198 | 6.0776 | -3.9888 | 3.7070 | 6.7468 |
| 3 | 82.9637 | 3.9104 | 24.5006 | 1.0000 | 2.7000 | 1.6301 | 5.2937 | 8.1599 | -10.0000 | 9.6568 | 6.6950 |

The spaces d and the shifts y change with the zoom. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 58.1002 | 1.0000 | 1.92286 / 20.88 |  |
| 2 | sphere | 33.8463 | 3.9600 | 1.55032 / 75.50 |  |
| 3 | sphere | -307.5720 | 0.1500 | air |  |
| 4 | sphere | 26.9294 | 2.9240 | 1.77250 / 49.62 |  |
| 5 | sphere | 75.7822 | d5 | air |  |
| 6 | even asphere | 143.4149 | 0.5000 | 1.88202 / 37.22 |  |
| 7 | even asphere | 11.9031 | 3.2000 | air |  |
| 8 | sphere | -16.9141 | 0.4000 | 1.83481 / 42.72 |  |
| 9 | sphere | 22.3735 | 2.1928 | 1.94595 / 17.98 |  |
| 10 | sphere | -25.1716 | 0.6325 | air |  |
| 11 | sphere | -14.7962 | 0.4000 | 1.83481 / 42.72 |  |
| 12 | sphere | 500.0000 | d12 | air |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | -38.7861 | 0.6400 | 1.5247 / 56.236 | freeform lens A, surface 13 in the patent |
| 15 | XY polynomial | -35.9330 | 0 | air | freeform lens A, surface 14 in the patent |
| 16 | coordinate break |  | 0.5000 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | -38.7861 | 0.6400 | 1.5247 / 56.236 | freeform lens B, surface 15 in the patent |
| 19 | XY polynomial | -35.9330 | 0 | air | freeform lens B, surface 16 in the patent |
| 20 | coordinate break |  | 0.5500 |  |  |
| 21 | sphere | infinity | d21 | air | stop, surface 17 in the patent |
| 22 | even asphere | 13.4093 | 3.2881 | 1.59201 / 67.02 | surface 18 in the patent |
| 23 | even asphere | -35.3650 | 0.2000 | air | surface 19 in the patent |
| 24 | sphere | 14.4408 | 3.0133 | 1.55032 / 75.50 | surface 20 in the patent |
| 25 | sphere | -38.6635 | 0.5000 | 1.91082 / 35.25 | surface 21 in the patent |
| 26 | sphere | 18.0000 | d26 | air | surface 22 in the patent |
| 27 | even asphere | 13.1771 | 2.6685 | 1.49710 / 81.56 | surface 23 in the patent |
| 28 | even asphere | -22.9941 | d28 | air | surface 24 in the patent |
| 29 | even asphere | -30.1414 | 0.4000 | 1.80420 / 46.50 | surface 25 in the patent |
| 30 | even asphere | 10.7600 | d30 | air | surface 26 in the patent |
| 31 | even asphere | 30.0000 | 2.5140 | 1.55332 / 61.68 | surface 27 in the patent |
| 32 | even asphere | -10.0172 | 1.0500 | air | surface 28 in the patent |
| 33 | sphere | infinity | 0.3000 | 1.51680 / 64.20 | filter or cover glass, surface 29 in the patent |
| 34 | sphere | infinity | 1.7500 | air | filter or cover glass, surface 30 in the patent |
| 35 | sphere | infinity | 0.7500 | 1.51680 / 64.20 | filter or cover glass, surface 31 in the patent |
| 36 | sphere | infinity | 0.7000 | air | filter or cover glass, surface 32 in the patent |
| 37 | sphere | infinity | 0.5000 | 1.51680 / 64.20 | filter or cover glass, surface 33 in the patent |
| 38 | sphere | infinity | 0.8000 | air | filter or cover glass, surface 34 in the patent |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 0.857815E-04 | 0.837914E-06 | -0.122202E-07 | 0 |
| 7 | 0 | 0.830743E-04 | 0.122415E-05 | 0.924242E-07 | -0.709530E-09 |
| 22 | 0 | -0.249204E-04 | 0.128444E-05 | -0.130173E-07 | 0 |
| 23 | 0 | 0.289971E-04 | 0.193471E-05 | -0.247764E-07 | 0 |
| 27 | 0 | -0.117490E-03 | 0.355087E-05 | -0.842477E-07 | 0 |
| 28 | 0 | 0.145047E-03 | 0.218327E-05 | -0.429988E-07 | 0 |
| 29 | 0 | -0.248457E-03 | 0.816196E-05 | 0.277077E-07 | 0 |
| 30 | 0 | -0.290707E-03 | 0.539813E-05 | 0.116561E-06 | 0 |
| 31 | 0 | 0.267184E-03 | -0.235796E-04 | 0.660651E-06 | -0.794752E-08 |
| 32 | 0 | 0.758550E-03 | -0.272476E-04 | 0.514152E-06 | -0.156939E-08 |

| term | surface 14 | surface 15 | surface 18 | surface 19 |
|---|---|---|---|---|
| K | -7.7111E+00 | 4.6841E-01 | -7.7111E+00 | 4.6841E-01 |
| x^0 y^1 | -2.1226E-02 | -2.7641E-02 | 2.1226E-02 | 2.7641E-02 |
| x^2 y^0 | 1.0485E-02 | 1.0903E-02 | 1.0485E-02 | 1.0903E-02 |
| x^0 y^2 | 9.2708E-03 | 9.7191E-03 | 9.2708E-03 | 9.7191E-03 |
| x^2 y^1 | 6.8875E-04 | 6.2737E-04 | -6.8875E-04 | -6.2737E-04 |
| x^0 y^3 | 5.4623E-05 | 3.7351E-05 | -5.4623E-05 | -3.7351E-05 |
| x^4 y^0 | 1.6288E-05 | 3.5022E-05 | 1.6288E-05 | 3.5022E-05 |
| x^2 y^2 | 8.3276E-05 | 1.2229E-04 | 8.3276E-05 | 1.2229E-04 |
| x^0 y^4 | 2.3319E-05 | 4.1307E-05 | 2.3319E-05 | 4.1307E-05 |
| x^4 y^1 | -6.7069E-06 | -6.3578E-06 | 6.7069E-06 | 6.3578E-06 |
| x^2 y^3 | -1.4486E-05 | -1.3721E-05 | 1.4486E-05 | 1.3721E-05 |
| x^0 y^5 | -6.9778E-07 | -6.3843E-07 | 6.9778E-07 | 6.3843E-07 |
| x^6 y^0 | 4.5851E-07 | 4.0128E-07 | 4.5851E-07 | 4.0128E-07 |
| x^4 y^2 | -1.0631E-06 | -1.2494E-06 | -1.0631E-06 | -1.2494E-06 |
| x^2 y^4 | -1.2193E-07 | -2.7578E-07 | -1.2193E-07 | -2.7578E-07 |
| x^0 y^6 | -1.3671E-07 | -1.6392E-07 | -1.3671E-07 | -1.6392E-07 |
| x^6 y^1 | -2.2949E-07 | -2.1954E-07 | 2.2949E-07 | 2.1954E-07 |
| x^4 y^3 | 7.4053E-07 | 7.0777E-07 | -7.4053E-07 | -7.0777E-07 |
| x^2 y^5 | 2.2902E-07 | 2.1753E-07 | -2.2902E-07 | -2.1753E-07 |
| x^0 y^7 | 1.0567E-08 | 1.0068E-08 | -1.0567E-08 | -1.0068E-08 |
| x^6 y^2 | 1.8312E-09 | 2.6030E-09 | 1.8312E-09 | 2.6030E-09 |
| x^4 y^4 | -7.7352E-09 | -5.6672E-09 | -7.7352E-09 | -5.6673E-09 |
| x^2 y^6 | -1.7793E-09 | -1.1519E-09 | -1.7793E-09 | -1.1579E-09 |
| x^0 y^8 | 1.3393E-10 | 1.9567E-10 | 1.3393E-10 | 1.9567E-10 |
| x^8 y^1 | 4.8579E-09 | 5.0369E-09 | -4.8579E-09 | -5.0369E-09 |
| x^6 y^3 | 2.6744E-09 | 2.2253E-09 | -2.6744E-09 | -2.2253E-09 |
| x^4 y^5 | -4.5179E-09 | -4.3030E-09 | 4.5179E-09 | 4.3030E-09 |
| x^2 y^7 | -5.4002E-10 | -5.1034E-10 | 5.4002E-10 | 5.1034E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | y13 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -y13 | 0 | 0 | 0 | decenter first |
| 17 | 0 | y17 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -y17 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx1 | focal length in x | position 1 | 4.6320 | mm | 0.0232 | printed | table 2 |
| fx2 | focal length in x | position 2 | 19.6124 | mm | 0.0981 | printed | table 2 |
| fx3 | focal length in x | position 3 | 82.9637 | mm | 0.415 | printed | table 2 |
| fy1 | focal length in y | position 1 | 4.6321 | mm | 0.0232 | printed | table 2 |
| fy2 | focal length in y | position 2 | 19.6052 | mm | 0.098 | printed | table 2 |
| fy3 | focal length in y | position 3 | 82.9637 | mm | 0.415 | printed | table 2 |
| Fx1 | F-number in x | position 1 | 2.0599 |  | 0.041 | printed | table 2 |
| Fx2 | F-number in x | position 2 | 3.7155 |  | 0.074 | printed | table 2 |
| Fx3 | F-number in x | position 3 | 3.9110 |  | 0.078 | printed | table 2 |
| Fy1 | F-number in y | position 1 | 2.0599 |  | 0.041 | printed | table 2 |
| Fy2 | F-number in y | position 2 | 3.7166 |  | 0.074 | printed | table 2 |
| Fy3 | F-number in y | position 3 | 3.9104 |  | 0.078 | printed | table 2 |

## Printed but not compared

- Values of the conditional expressions; distortion grids; spot diagrams. See [text.md](../text.md)
  and the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. It gives the printed focal lengths in all three positions within 0.3%, and the F-numbers
  within about 1% with the stop described below.
- The fields above belong to position 1. In position 3 the figure with the spots has (2.149, 1.206)
  and (2.149, -1.206).
- Corrected: the patent prints the size of the stop, 4.4522, 3.3734, 3.3475, as "diaphragm
  diameter", but only with twice this size does the lens have the printed F-numbers. So the printed
  number is the radius. In example 3 the printed number is the diameter.
- The second freeform lens is the first one turned by 180 deg about the axis, so each coefficient is
  printed twice, with the sign of the odd powers of y reversed. This shows most misprints.
- Corrected: the glass behind surface 21 of the patent is 1.91082 / 35.25 (HOYA TAFD35). The patent
  prints 1.88100 / 40.14. With the printed glass the focal length is 1.8% too short in position 1,
  and the picture is blurred by about 0.15 mm in every position. A fit of this index alone gives
  1.9100, and with the numbers of this glass blue, yellow and red light are sharp as well. A change
  of a radius nearby also sharpens yellow light, but not blue and red.
- Corrected in the freeform terms, with the other lens as proof: y of surface 15 is 2.1226E-02
  (printed 2.126E-02); x^6 y^3 of surface 14 is 2.2253E-09 (printed 2.22536-09); the second "X2Y2"
  of surface 16 is x^2 y^3; "2Y" of surface 14 is x^2 y.
- Surfaces 14 and 16 differ in the last digits of x^4 y^4 (-5.6672E-09, -5.6673E-09) and in x^2 y^6
  (-1.1519E-09, -1.1579E-09). Both are left as printed.
- The spaces for an object at 800 mm are in the text, but not here.
