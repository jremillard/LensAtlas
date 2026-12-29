# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for an arc with a radius of 100 mm

- lens: US9182578B2/table-9
- source: US9182578B2
- example: tables 9 and 10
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
use only the part beside it. This is the first version of the system in figure 13, for the field in
figure 14.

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

- Object at a distance of 1706.852 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 260). The field of the patent is an arc with a radius
  of 100 mm, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 9.8 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2211.694 | -1171.503 | mirror | mirror 1 |
| 2 | XY polynomial | -70111.595 | 497.220 | mirror | mirror 2 |
| 3 | sphere | infinity | 278.441 | air | plane of the stop |
| 4 | XY polynomial | 574.135 | -603.973 | mirror | mirror 3 |
| 5 | XY polynomial | 949.942 | 1191.775 | mirror | mirror 4 |
| 6 | XY polynomial | 637.738 | -459.737 | mirror | mirror 5 |
| 7 | XY polynomial | 551.719 | 533.737 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 6.440422E-06 | 1.809739E-05 | -2.455162E-05 | -4.084923E-06 | -2.145767E-05 | -2.537494E-05 |
| x^0 y^2 | 8.430224E-07 | -4.745786E-06 | -6.711394E-06 | -1.760988E-06 | 2.083289E-05 | -2.309902E-05 |
| x^2 y^1 | -6.973758E-10 | -1.222234E-08 | -1.289693E-07 | -8.720806E-09 | -3.235177E-07 | -6.591031E-09 |
| x^0 y^3 | -1.120641E-09 | 3.840368E-08 | 7.271177E-08 | -1.683625E-09 | -1.525312E-07 | -9.497194E-10 |
| x^4 y^0 | -4.545051E-12 | -1.666291E-10 | -1.677261E-09 | -4.101371E-12 | 3.457512E-09 | -3.930372E-11 |
| x^2 y^2 | -1.757585E-11 | -3.699055E-10 | -4.951445E-09 | -2.213510E-11 | 7.712103E-09 | -8.376725E-11 |
| x^0 y^4 | -2.875988E-12 | -2.532666E-10 | -2.200912E-09 | -4.149491E-12 | 2.595458E-09 | -3.171961E-11 |
| x^4 y^1 | 4.475026E-16 | -1.437171E-14 | -1.829099E-12 | -6.006398E-15 | 5.482702E-12 | -6.754713E-15 |
| x^2 y^3 | 1.625425E-14 | 3.887015E-13 | -6.199980E-12 | -2.739672E-14 | -5.792934E-13 | -8.955419E-15 |
| x^0 y^5 | 1.004330E-15 | 1.252514E-13 | -5.442856E-12 | 2.643623E-15 | 2.337886E-12 | 1.350153E-15 |
| x^6 y^0 | -2.874501E-18 | -1.500330E-16 | -1.930382E-15 | -1.662718E-18 | 4.510516E-14 | -6.246775E-17 |
| x^4 y^2 | -7.719974E-18 | -5.702004E-16 | -3.723625E-15 | 1.029945E-17 | 1.042903E-13 | -1.735303E-16 |
| x^2 y^4 | -2.283242E-17 | -9.266115E-16 | -1.896700E-14 | -3.349600E-17 | 1.627047E-13 | -1.563252E-16 |
| x^0 y^6 | -4.430008E-18 | -1.948919E-16 | -1.496141E-14 | 1.253109E-18 | 2.922906E-14 | -4.350994E-17 |
| x^6 y^1 | 2.308875E-21 | 1.440569E-18 | 2.225387E-17 | 1.353391E-22 | -3.140619E-16 | -2.621855E-20 |
| x^4 y^3 | 1.559820E-21 | 7.102973E-19 | 2.100100E-18 | 4.703675E-20 | -9.518857E-17 | -7.613578E-20 |
| x^2 y^5 | 1.301947E-20 | 2.792593E-18 | -1.637805E-17 | -2.187060E-20 | -5.179719E-16 | -4.445347E-20 |
| x^0 y^7 | 7.564025E-22 | -6.066381E-20 | -6.060912E-18 | -4.969718E-21 | -5.683367E-16 | -9.425609E-21 |
| x^8 y^0 | -1.739199E-24 | -1.141691E-21 | 4.549044E-20 | 3.960836E-24 | 3.042200E-19 | -8.279354E-23 |
| x^6 y^2 | -5.507588E-24 | -3.914580E-21 | 1.514717E-20 | 5.403814E-24 | 5.999171E-18 | -3.143517E-22 |
| x^4 y^4 | -4.282177E-24 | -1.120110E-21 | -7.281242E-20 | 4.444708E-23 | 1.404983E-17 | -4.727349E-22 |
| x^2 y^6 | -6.506793E-24 | -4.177508E-21 | -1.580950E-20 | -1.023938E-23 | 9.166057E-18 | -2.648288E-22 |
| x^0 y^8 | -4.552481E-25 | 3.619444E-22 | 7.408324E-21 | -4.202482E-24 | -4.914722E-18 | -3.874529E-23 |
| x^8 y^1 | 0 | 0 | 0 | 0 | 1.652709E-20 | -8.704967E-26 |
| x^6 y^3 | 0 | 0 | 0 | 0 | 6.053030E-20 | -3.704947E-25 |
| x^4 y^5 | 0 | 0 | 0 | 0 | 1.121235E-19 | -4.213250E-25 |
| x^2 y^7 | 0 | 0 | 0 | 0 | 7.847277E-20 | -3.368938E-25 |
| x^0 y^9 | 0 | 0 | 0 | 0 | -5.545599E-20 | -1.258716E-25 |
| x^10 y^0 | 0 | 0 | 0 | 0 | 3.252077E-23 | -5.837328E-29 |
| x^8 y^2 | 0 | 0 | 0 | 0 | 8.140700E-23 | -4.377557E-28 |
| x^6 y^4 | 0 | 0 | 0 | 0 | 2.587758E-22 | -5.485181E-28 |
| x^4 y^6 | 0 | 0 | 0 | 0 | 3.419017E-22 | 1.950181E-28 |
| x^2 y^8 | 0 | 0 | 0 | 0 | 1.209030E-22 | 6.789601E-28 |
| x^0 y^10 | 0 | 0 | 0 | 0 | -1.787741E-22 | 3.081247E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.13621e-4 mm (rms) as the smallest and
  8.0063e-4 mm as the largest, and the largest lies outside the used field. The rest is only circles
  in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.89 um (rms) in the middle of the field. At the wafer that is 0.22 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
