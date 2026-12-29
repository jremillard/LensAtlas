# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for a field that is wide in the middle and narrow at its ends

- lens: US9182578B2/table-13
- source: US9182578B2
- example: tables 13 and 14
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
The mirrors are XY polynomials up to order 10, symmetric in x. The mirrors have one common axis and
use only the part beside it. This is a version of the system in figure 13, for the field in figure
22.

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

- Object at a distance of 1710.182 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 260). The field of the patent is a field that is wide
  in the middle and narrow at its ends, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 10.4 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2208.923 | -1173.379 | mirror | mirror 1 |
| 2 | XY polynomial | -49945.312 | 510.178 | mirror | mirror 2 |
| 3 | sphere | infinity | 266.671 | air | plane of the stop |
| 4 | XY polynomial | 568.251 | -605.323 | mirror | mirror 3 |
| 5 | XY polynomial | 948.689 | 1196.188 | mirror | mirror 4 |
| 6 | XY polynomial | 642.870 | -458.681 | mirror | mirror 5 |
| 7 | XY polynomial | 552.760 | 532.690 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 4.447765E-06 | 1.297266E-05 | -1.789807E-05 | -3.188133E-06 | -1.905669E-05 | -2.248554E-05 |
| x^0 y^2 | 4.942860E-07 | -7.422338E-06 | 6.034070E-06 | -1.770628E-06 | 1.328809E-05 | -2.052478E-05 |
| x^2 y^1 | 2.913995E-10 | 2.048130E-08 | 5.278265E-09 | -2.948957E-09 | -3.899142E-07 | -5.616536E-09 |
| x^0 y^3 | -1.577492E-09 | 4.203833E-08 | 1.221239E-07 | -1.639103E-09 | -2.368506E-07 | -2.423020E-09 |
| x^4 y^0 | -6.610612E-12 | -2.195502E-10 | -1.462244E-09 | 2.604282E-13 | 2.290513E-09 | -3.292426E-11 |
| x^2 y^2 | -1.326418E-11 | -5.253799E-10 | -4.081891E-09 | -9.470547E-12 | 4.837344E-09 | -6.803081E-11 |
| x^0 y^4 | -3.418205E-12 | -2.262255E-10 | -2.548122E-09 | -4.647794E-12 | 1.904336E-09 | -2.523468E-11 |
| x^4 y^1 | 4.061520E-15 | 2.631205E-15 | 3.512833E-12 | 1.287979E-14 | 5.388995E-12 | -1.796944E-14 |
| x^2 y^3 | -1.485455E-16 | 5.409775E-13 | -4.116023E-12 | -3.123463E-15 | 2.411935E-12 | -2.242840E-14 |
| x^0 y^5 | 1.192961E-15 | -1.688167E-14 | -8.041649E-12 | 1.949553E-15 | 4.077273E-12 | -3.532635E-15 |
| x^6 y^0 | -3.433981E-18 | -2.616708E-17 | 7.543746E-16 | 4.057332E-18 | 7.625627E-14 | -4.382985E-17 |
| x^4 y^2 | -1.281220E-17 | -1.695190E-16 | 3.596898E-14 | 3.619899E-17 | 2.035406E-13 | -1.016328E-16 |
| x^2 y^4 | -5.536058E-18 | -1.647196E-15 | -3.385458E-14 | 1.121335E-17 | 1.737294E-13 | -1.095880E-16 |
| x^0 y^6 | -3.680023E-18 | -1.514629E-16 | -3.006187E-14 | 1.623547E-18 | 6.127783E-15 | -3.435241E-17 |
| x^6 y^1 | 3.442613E-21 | 1.906301E-18 | 6.224900E-17 | 1.677695E-20 | -8.156770E-16 | -8.842793E-20 |
| x^4 y^3 | 2.117723E-21 | 1.549466E-18 | 2.070471E-16 | 4.534790E-20 | -1.432152E-15 | -2.263253E-19 |
| x^2 y^5 | 7.711036E-21 | 6.343042E-18 | -1.079312E-16 | 3.091464E-20 | -7.919817E-16 | -7.724029E-20 |
| x^0 y^7 | 1.000834E-21 | 5.509687E-19 | -5.746540E-17 | -3.260789E-22 | -7.755634E-16 | -4.690271E-21 |
| x^8 y^0 | -2.328687E-24 | -2.200924E-21 | 2.661303E-20 | 4.774222E-24 | -1.059071E-18 | -3.050361E-23 |
| x^6 y^2 | -3.865053E-24 | -6.616329E-21 | 1.701169E-19 | 1.898916E-23 | 4.807194E-18 | 9.693167E-25 |
| x^4 y^4 | -8.909681E-25 | -1.453180E-21 | 2.970104E-19 | 1.928959E-23 | 2.045204E-17 | -1.140100E-22 |
| x^2 y^6 | -9.155583E-24 | -1.051477E-20 | -2.101894E-19 | 1.320046E-23 | 2.434474E-17 | -2.011237E-22 |
| x^0 y^8 | -1.601133E-24 | -1.070720E-21 | -7.527280E-20 | -1.617176E-24 | -3.953909E-18 | -6.110131E-23 |
| x^8 y^1 | 0 | 0 | 0 | 0 | 4.802158E-20 | -3.443419E-25 |
| x^6 y^3 | 0 | 0 | 0 | 0 | 1.633170E-19 | -1.183775E-24 |
| x^4 y^5 | 0 | 0 | 0 | 0 | 1.974937E-19 | -9.527576E-25 |
| x^2 y^7 | 0 | 0 | 0 | 0 | 2.477745E-19 | -3.590753E-25 |
| x^0 y^9 | 0 | 0 | 0 | 0 | -4.853431E-20 | -5.518328E-26 |
| x^10 y^0 | 0 | 0 | 0 | 0 | 7.925809E-23 | 1.603541E-28 |
| x^8 y^2 | 0 | 0 | 0 | 0 | 4.074446E-22 | 9.128942E-28 |
| x^6 y^4 | 0 | 0 | 0 | 0 | 6.612033E-22 | 1.737677E-27 |
| x^4 y^6 | 0 | 0 | 0 | 0 | 3.488545E-22 | 1.580440E-27 |
| x^2 y^8 | 0 | 0 | 0 | 0 | 4.670427E-22 | 8.332975E-28 |
| x^0 y^10 | 0 | 0 | 0 | 0 | -2.294853E-22 | 2.388901E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.82307e-5 mm (rms) as the smallest and
  1.8553e-4 mm as the largest, and the largest lies outside the used field. The rest is only circles
  in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.97 um (rms) in the middle of the field. At the wafer that is 0.24 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
