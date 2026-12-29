# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for a wedge-shaped field

- lens: US9182578B2/table-15
- source: US9182578B2
- example: tables 15 and 16
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror
- materials: mirrors
- configurations: 1
- object: finite
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and illumination optical system".
The mirrors are XY polynomials up to order 8. The mirrors have one common axis and use only the part
beside it. This is the system in figure 25. It is not symmetric: the polynomials have odd powers of
x too.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors, so it
  changes nothing.
- The mirrors are not shifted or turned. They are pieces cut from surfaces around one common axis,
  and the light uses only the part beside it.

## System

- Object at a distance of 1689.899 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 260). The field of the patent is a wedge-shaped field,
  its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 11.34 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2210.334 | -1199.401 | mirror | mirror 1 |
| 2 | XY polynomial | -39012.605 | 540.555 | mirror | mirror 2 |
| 3 | sphere | infinity | 266.988 | air | plane of the stop |
| 4 | XY polynomial | 574.318 | -606.068 | mirror | mirror 3 |
| 5 | XY polynomial | 949.025 | 1193.466 | mirror | mirror 4 |
| 6 | XY polynomial | 642.049 | -459.980 | mirror | mirror 5 |
| 7 | XY polynomial | 551.772 | 533.980 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^1 y^0 | -3.824578E-04 | -2.491448E-04 | -1.744756E-04 | 7.535770E-05 | -1.015618E-04 | 3.187012E-04 |
| x^0 y^1 | 5.085775E-04 | -1.213873E-03 | -7.674418E-03 | -8.114756E-04 | 3.085998E-03 | 9.570101E-04 |
| x^2 y^0 | 4.038917E-06 | 5.661011E-06 | 9.889925E-06 | -1.689391E-06 | -4.431777E-05 | -2.265529E-05 |
| x^1 y^1 | -9.236997E-07 | -2.607748E-06 | 6.227871E-07 | 3.079079E-07 | -7.987044E-06 | -3.674092E-07 |
| x^0 y^2 | 7.218239E-07 | -9.908183E-06 | -1.212227E-05 | -1.295899E-06 | 3.206416E-05 | -2.214899E-05 |
| x^3 y^0 | -1.680508E-10 | 1.387094E-09 | -1.843327E-09 | -1.776594E-10 | -2.248979E-08 | 2.585388E-10 |
| x^2 y^1 | 7.312532E-09 | 5.034857E-08 | 3.824130E-08 | -1.213293E-10 | -2.755092E-07 | 3.634433E-10 |
| x^1 y^2 | 1.508594E-09 | 9.375900E-09 | 3.490745E-08 | 5.757043E-10 | -3.964728E-08 | 1.888641E-10 |
| x^0 y^3 | -2.109040E-09 | 4.559342E-08 | 5.851897E-08 | 4.759581E-10 | -1.340763E-07 | 3.471563E-09 |
| x^4 y^0 | -8.760876E-12 | -2.277959E-10 | -1.582707E-09 | 1.168916E-14 | 2.260746E-09 | -3.762556E-11 |
| x^3 y^1 | 1.378062E-12 | -3.242529E-12 | -1.132115E-10 | -1.353495E-12 | 3.022756E-11 | -1.549540E-12 |
| x^2 y^2 | -2.501304E-11 | -6.594960E-10 | -3.553667E-09 | -7.017119E-12 | 4.559709E-09 | -7.494488E-11 |
| x^1 y^3 | -5.400663E-13 | 9.859620E-13 | 3.170324E-11 | -1.200686E-13 | 6.560089E-12 | 1.403628E-13 |
| x^0 y^4 | -3.534105E-12 | -2.951925E-10 | -1.940671E-09 | -3.028945E-12 | 1.234646E-09 | -3.261273E-11 |
| x^5 y^0 | -2.670412E-16 | -3.786020E-15 | -6.340135E-16 | -3.524846E-16 | 2.251434E-13 | 3.386125E-16 |
| x^4 y^1 | 1.557431E-14 | 1.964863E-13 | -4.176107E-13 | 9.030892E-15 | 4.301462E-12 | 4.544606E-15 |
| x^3 y^2 | -5.963487E-15 | 1.922075E-14 | -1.175192E-12 | -4.863707E-15 | -2.166782E-15 | 8.594699E-16 |
| x^2 y^3 | 7.041093E-15 | 1.199097E-12 | -2.056518E-12 | -5.292366E-15 | -5.566757E-12 | 1.278078E-14 |
| x^1 y^4 | -9.670938E-16 | -1.037176E-13 | -1.248780E-12 | 2.455694E-16 | 7.887246E-13 | -6.351312E-16 |
| x^0 y^5 | 1.138080E-15 | 5.438584E-14 | -6.413872E-12 | 7.667682E-16 | -2.590126E-12 | 9.084047E-15 |
| x^6 y^0 | 1.897079E-19 | 7.816988E-17 | -2.270474E-15 | 3.464352E-18 | 7.906581E-14 | -6.223197E-17 |
| x^5 y^1 | 9.882396E-19 | 8.399415E-18 | 9.152020E-17 | -2.715922E-18 | -5.326248E-15 | -4.451651E-18 |
| x^4 y^2 | -4.219005E-17 | -1.051213E-15 | 5.650461E-15 | 3.532461E-17 | 1.879515E-13 | -1.668805E-16 |
| x^3 y^3 | 1.196634E-17 | 1.278066E-17 | -9.133328E-15 | -1.204538E-17 | -6.967022E-15 | -9.080723E-18 |
| x^2 y^4 | 7.917510E-18 | -2.513462E-15 | -2.054696E-14 | 4.238235E-18 | 1.369818E-13 | -1.462059E-16 |
| x^1 y^5 | 4.802504E-19 | 4.692660E-16 | -9.392364E-15 | 1.159111E-18 | 8.442641E-15 | -1.906202E-18 |
| x^0 y^6 | -3.136199E-18 | 4.922332E-16 | -3.782993E-14 | 4.680312E-18 | 3.693808E-14 | -4.844600E-17 |
| x^7 y^0 | -2.059530E-22 | -1.709076E-20 | 1.394530E-18 | 3.940211E-22 | -8.812031E-18 | 1.155921E-21 |
| x^6 y^1 | -8.459960E-21 | -6.416751E-19 | 3.483558E-17 | 1.881820E-20 | -2.282653E-16 | -1.128686E-20 |
| x^5 y^2 | -1.111619E-21 | -8.777329E-20 | 2.752326E-18 | -8.153281E-21 | 2.646186E-17 | 6.079076E-21 |
| x^4 y^3 | 4.116566E-20 | 2.965495E-18 | 8.344352E-17 | 6.496392E-20 | -9.590811E-16 | -2.852777E-20 |
| x^3 y^4 | -1.097971E-20 | -1.527308E-19 | -3.283686E-17 | -1.597587E-20 | 4.758813E-17 | 1.587677E-20 |
| x^2 y^5 | -1.683219E-20 | 3.252516E-18 | -8.955168E-17 | 3.056826E-20 | -1.027312E-15 | 1.932218E-20 |
| x^1 y^6 | 1.210592E-21 | -9.036783E-19 | -3.012777E-17 | 6.167926E-22 | 9.927743E-17 | 7.260507E-21 |
| x^0 y^7 | -1.542479E-21 | -1.900389E-18 | -1.036143E-16 | 3.332811E-21 | -1.318904E-16 | 1.896820E-20 |
| x^8 y^0 | -1.819407E-24 | -1.597631E-21 | 1.497390E-20 | 3.321663E-24 | -1.671646E-18 | -1.003686E-22 |
| x^7 y^1 | 4.782183E-25 | 3.174037E-22 | 1.677343E-20 | 6.402843E-25 | 4.151157E-19 | -1.046049E-23 |
| x^6 y^2 | 4.242719E-24 | -1.771859E-22 | 1.335246E-19 | 2.800759E-23 | -1.889296E-18 | -3.129448E-22 |
| x^5 y^3 | 2.689033E-25 | 2.814478E-22 | 1.271535E-20 | -9.658074E-24 | 5.933757E-19 | -4.961756E-23 |
| x^4 y^4 | -2.239202E-23 | -5.552341E-21 | 5.212611E-20 | 4.679006E-23 | -4.185514E-18 | -4.623757E-22 |
| x^3 y^5 | 3.836067E-24 | 1.234467E-22 | -4.066449E-20 | -1.063642E-23 | -2.073035E-19 | -5.120967E-23 |
| x^2 y^6 | 2.389252E-24 | -3.581728E-21 | -2.529166E-19 | 2.807671E-23 | -3.186546E-18 | -3.109520E-22 |
| x^1 y^7 | -9.277273E-25 | 5.905946E-22 | -3.539341E-20 | -8.214655E-25 | 2.408285E-19 | -1.550095E-23 |
| x^0 y^8 | 4.869363E-25 | 1.829224E-21 | -1.527198E-19 | 7.556827E-25 | 9.696593E-19 | -8.260716E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.11318e-4 mm (rms) as the smallest and
  0.65788e-4 mm as the largest, and the largest lies outside the used field. The rest is only
  circles in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.56 um (rms) in the middle of the field. At the wafer that is 0.14 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
