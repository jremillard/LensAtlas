# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for a butterfly-shaped field

- lens: US9182578B2/table-11
- source: US9182578B2
- example: tables 11 and 12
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
19.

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

- Object at a distance of 1708.232 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 248). The field of the patent is a butterfly-shaped
  field, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 9.1 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2212.972 | -1166.393 | mirror | mirror 1 |
| 2 | XY polynomial | -65016.245 | 492.263 | mirror | mirror 2 |
| 3 | sphere | infinity | 282.345 | air | plane of the stop |
| 4 | XY polynomial | 574.317 | -604.029 | mirror | mirror 3 |
| 5 | XY polynomial | 949.891 | 1192.142 | mirror | mirror 4 |
| 6 | XY polynomial | 637.269 | -459.359 | mirror | mirror 5 |
| 7 | XY polynomial | 551.874 | 533.359 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 5.175765E-06 | 1.583433E-05 | -2.475627E-05 | -3.414877E-06 | -2.618049E-05 | -2.520636E-05 |
| x^0 y^2 | 1.055465E-06 | -5.138951E-06 | -6.326936E-06 | -2.084452E-06 | 2.459988E-05 | -2.166868E-05 |
| x^2 y^1 | 2.971955E-09 | 1.471857E-08 | -3.361463E-08 | -4.313125E-09 | -3.175820E-07 | -4.081296E-09 |
| x^0 y^3 | -2.202870E-09 | 4.370157E-08 | 4.585420E-08 | -8.878262E-10 | -2.363718E-07 | -1.730758E-09 |
| x^4 y^0 | -5.197111E-12 | -2.042188E-10 | -1.453456E-09 | -1.253979E-12 | 2.256740E-09 | -3.945822E-11 |
| x^2 y^2 | -2.287668E-11 | -4.902277E-10 | -4.023607E-09 | -1.812394E-11 | 5.077150E-09 | -7.702777E-11 |
| x^0 y^4 | -3.063349E-12 | -2.640177E-10 | -2.229404E-09 | -3.304145E-12 | 2.012253E-09 | -2.967909E-11 |
| x^4 y^1 | 6.767629E-16 | -1.345893E-13 | 2.525315E-12 | 1.668849E-15 | 9.936822E-12 | -1.004042E-14 |
| x^2 y^3 | 1.878443E-14 | 3.772115E-13 | -4.008622E-12 | -3.382883E-14 | 7.740051E-12 | -8.510393E-15 |
| x^0 y^5 | 2.557808E-15 | 7.052244E-14 | -4.658097E-12 | 9.622637E-16 | 3.577374E-12 | 1.136438E-15 |
| x^6 y^0 | -4.132260E-18 | 8.457018E-17 | 2.623034E-16 | 3.090602E-18 | 8.766576E-14 | -6.200251E-17 |
| x^4 y^2 | -9.203793E-18 | 4.322167E-16 | 3.260458E-14 | -1.045152E-17 | 2.354718E-13 | -1.517964E-16 |
| x^2 y^4 | -1.905623E-17 | -7.189200E-16 | -1.885305E-14 | -6.314174E-17 | 1.870847E-13 | -1.472778E-16 |
| x^0 y^6 | -5.045610E-18 | -1.216565E-16 | -1.572458E-14 | -1.214861E-18 | 1.649492E-14 | -4.264526E-17 |
| x^6 y^1 | 8.419734E-21 | 2.333036E-18 | 5.598298E-17 | 1.667348E-20 | -1.001467E-15 | -6.041148E-20 |
| x^4 y^3 | 2.935993E-21 | 1.829654E-18 | 2.145860E-16 | -4.228103E-20 | -1.669135E-15 | -1.530591E-19 |
| x^2 y^5 | 6.308924E-21 | 3.236261E-18 | -2.668704E-17 | -6.916460E-20 | -6.422030E-16 | -4.082505E-20 |
| x^0 y^7 | -4.631514E-23 | 4.309929E-20 | -2.740321E-17 | -3.801023E-21 | -5.813536E-16 | -1.593143E-21 |
| x^8 y^0 | -2.281379E-24 | -2.622880E-21 | 3.539429E-20 | 4.365486E-24 | -1.482299E-18 | -7.695599E-23 |
| x^6 y^2 | -9.901357E-24 | -1.004117E-20 | 2.083558E-19 | 1.612842E-23 | 4.965438E-18 | -1.861467E-22 |
| x^4 y^4 | -2.438227E-24 | -4.156733E-21 | 3.837003E-19 | -4.784528E-23 | 2.383893E-17 | -3.148424E-22 |
| x^2 y^6 | -4.557436E-24 | -6.205907E-21 | -4.789634E-20 | -4.248009E-23 | 2.408743E-17 | -2.839728E-22 |
| x^0 y^8 | -3.429856E-25 | -2.170731E-22 | -4.030925E-20 | -4.298735E-24 | -2.094352E-18 | -6.431471E-23 |
| x^8 y^1 | 0 | 0 | 0 | 0 | 6.761982E-20 | -2.076405E-25 |
| x^6 y^3 | 0 | 0 | 0 | 0 | 2.621230E-19 | -7.705600E-25 |
| x^4 y^5 | 0 | 0 | 0 | 0 | 3.100225E-19 | -6.917795E-25 |
| x^2 y^7 | 0 | 0 | 0 | 0 | 2.310071E-19 | -2.710050E-25 |
| x^0 y^9 | 0 | 0 | 0 | 0 | -3.240950E-20 | -5.319277E-26 |
| x^10 y^0 | 0 | 0 | 0 | 0 | 9.945189E-23 | -4.660495E-29 |
| x^8 y^2 | 0 | 0 | 0 | 0 | 6.059499E-22 | 5.794699E-29 |
| x^6 y^4 | 0 | 0 | 0 | 0 | 1.186303E-21 | 5.574376E-28 |
| x^4 y^6 | 0 | 0 | 0 | 0 | 8.412657E-22 | 8.619569E-28 |
| x^2 y^8 | 0 | 0 | 0 | 0 | 4.556447E-22 | 5.617836E-28 |
| x^0 y^10 | 0 | 0 | 0 | 0 | -1.600719E-22 | 1.656977E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.12567e-4 mm (rms) as the smallest and
  4.0369e-4 mm as the largest, and the largest lies outside the used field. The rest is only circles
  in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.59 um (rms) in the middle of the field. At the wafer that is 0.15 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
