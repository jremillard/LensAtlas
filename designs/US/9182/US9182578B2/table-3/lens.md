# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for an arc with a radius of 250 mm at the mask

- lens: US9182578B2/table-3
- source: US9182578B2
- example: tables 3 and 4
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
use only the part beside it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  x and y divided by the normalization radius r_norm first. The patent prints X2Y3 for x^2 y^3.
- The mirrors are not shifted or turned. They are pieces cut from surfaces around one common axis,
  and the light uses only the part beside it.

## System

- Object at a distance of 1718.230 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 268). The field of the patent is an arc with a radius
  of 250 mm at the mask, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 10.74 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2206.059 | -1158.713 | mirror | mirror 1 |
| 2 | XY polynomial | -97862.835 | 502.097 | mirror | mirror 2 |
| 3 | sphere | infinity | 251.443 | air | plane of the stop |
| 4 | XY polynomial | 566.109 | -603.402 | mirror | mirror 3 |
| 5 | XY polynomial | 948.170 | 1199.811 | mirror | mirror 4 |
| 6 | XY polynomial | 645.031 | -450.209 | mirror | mirror 5 |
| 7 | XY polynomial | 556.390 | 526.137 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 |
| x^2 y^0 | 2.476720E-06 | 9.305509E-06 | -4.875943E-06 | 3.760601E-07 | 4.722663E-06 | -8.822404E-06 |
| x^0 y^2 | -3.606949E-07 | -4.975142E-06 | -2.405405E-07 | 9.980364E-07 | 2.322883E-06 | -8.953779E-06 |
| x^2 y^1 | -6.338686E-09 | 2.251930E-08 | 1.596846E-07 | 2.183065E-09 | -3.531721E-07 | 5.902310E-10 |
| x^0 y^3 | -3.207737E-09 | 2.489371E-08 | 1.895165E-07 | 9.947794E-10 | -3.235813E-07 | 5.259488E-09 |
| x^4 y^0 | -1.395870E-11 | -4.669327E-10 | -2.037128E-09 | 1.160757E-11 | 2.685432E-09 | 1.589061E-11 |
| x^2 y^2 | -4.995708E-12 | -1.005020E-09 | -1.875449E-09 | 2.972624E-12 | 3.832468E-09 | 2.443942E-11 |
| x^0 y^4 | -3.150050E-12 | -1.628884E-10 | -1.268000E-09 | -5.802260E-13 | 1.852850E-09 | 1.391673E-11 |
| x^4 y^1 | 2.182446E-14 | 1.974129E-13 | 2.242638E-11 | 6.186620E-14 | -4.053689E-13 | -5.595759E-14 |
| x^2 y^3 | -1.495388E-14 | 2.228949E-12 | 2.857248E-11 | -3.196206E-14 | 3.232229E-11 | -1.342033E-13 |
| x^0 y^5 | -1.299854E-15 | -9.405493E-13 | 2.198428E-12 | -8.834601E-16 | 2.206795E-11 | -6.377158E-14 |
| x^6 y^0 | -1.496093E-17 | -3.696595E-16 | 6.843163E-15 | 2.106462E-17 | 2.547868E-13 | 1.831653E-16 |
| x^4 y^2 | -1.181951E-16 | -7.579027E-15 | 2.261987E-13 | 1.767659E-16 | 1.048404E-12 | 6.645128E-16 |
| x^2 y^4 | -5.234558E-17 | -1.840810E-14 | -7.868547E-14 | -3.367574E-17 | 4.653243E-13 | 7.273029E-16 |
| x^0 y^6 | -7.011186E-18 | -2.273215E-16 | -5.881065E-14 | 1.125919E-17 | -2.814835E-13 | 2.553243E-16 |
| x^6 y^1 | 3.563578E-20 | 2.665788E-17 | 2.334597E-16 | 5.205048E-20 | -3.436184E-15 | -3.855364E-19 |
| x^4 y^3 | 1.576151E-19 | 1.178128E-16 | 1.905591E-15 | 2.814810E-19 | -1.190690E-14 | -1.147018E-18 |
| x^2 y^5 | 8.234406E-20 | 5.837055E-17 | -1.275417E-15 | 6.975384E-21 | -1.484315E-14 | -7.609955E-19 |
| x^0 y^7 | 7.928051E-22 | 8.016905E-18 | -1.980583E-16 | 1.675319E-21 | -9.076707E-15 | -1.296533E-19 |
| x^8 y^0 | -1.351158E-23 | -1.514317E-20 | -8.546129E-20 | 3.673454E-23 | -8.049612E-18 | 9.138728E-22 |
| x^6 y^2 | 9.136218E-23 | -2.262384E-19 | -1.293762E-18 | 2.035835E-22 | -3.428225E-17 | 4.019705E-21 |
| x^4 y^4 | 1.217750E-22 | -4.557617E-19 | 5.839925E-18 | 9.888590E-22 | 7.897231E-17 | 6.767444E-21 |
| x^2 y^6 | 3.777958E-23 | 1.754370E-19 | -1.096470E-17 | 9.185971E-23 | 2.589767E-16 | 4.353008E-21 |
| x^0 y^8 | -1.147426E-24 | -3.182359E-21 | -1.542770E-18 | -1.934399E-25 | 2.811562E-17 | 8.551744E-22 |
| x^8 y^1 | -1.880382E-26 | -1.852426E-24 | -7.718379E-21 | 1.394945E-25 | 2.810342E-19 | -2.296127E-24 |
| x^6 y^3 | -4.858272E-25 | 4.369651E-22 | -3.072406E-20 | 7.425185E-25 | 1.814876E-18 | -1.044172E-23 |
| x^4 y^5 | -5.230332E-25 | 3.272886E-22 | -1.447244E-20 | 2.440397E-24 | 4.942891E-18 | -1.587384E-23 |
| x^2 y^7 | -2.221082E-25 | -1.305854E-21 | -6.310080E-20 | 1.958521E-25 | 5.622597E-18 | -9.049360E-24 |
| x^0 y^9 | -1.082999E-26 | -3.718772E-23 | -1.350725E-20 | 3.280081E-26 | 6.439151E-19 | -8.965376E-25 |
| x^10 y^0 | 1.230055E-29 | 7.557711E-26 | -9.783298E-24 | -2.206201E-31 | 6.699570E-22 | 7.728826E-27 |
| x^8 y^2 | 6.992811E-29 | 3.415831E-25 | -4.923798E-23 | 4.348419E-28 | 6.757513E-21 | 4.374342E-26 |
| x^6 y^4 | 4.414591E-28 | 1.696061E-25 | -1.276773E-22 | 1.215158E-27 | 2.179366E-20 | 1.012533E-25 |
| x^4 y^6 | 3.555369E-28 | 8.298611E-25 | -9.542249E-23 | 2.285914E-27 | 3.644510E-20 | 1.104028E-25 |
| x^2 y^8 | 1.503038E-28 | 1.982530E-24 | -1.509712E-22 | 2.033490E-28 | 2.795631E-20 | 5.238522E-26 |
| x^0 y^10 | 1.221013E-29 | 5.971944E-26 | -3.617937E-23 | 2.819248E-29 | 2.030488E-21 | 8.149163E-27 |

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
  mask within 0.71 um (rms) in the middle of the field. At the wafer that is 0.18 um. The
  magnification comes out as 1/4.000 in x and 1/3.999 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
