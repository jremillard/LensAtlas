# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.45, second biconic design

- lens: US10139734B2/figure-6
- source: US10139734B2
- example: FIG. 6, tables 1 to 3 for FIG. 6
- type: lithography, mirrors
- elements: 6
- surfaces: biconic with XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.45
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical unit and projection exposure apparatus
for projection lithography, having such imaging optical unit". The mirrors are biconic surfaces with
an XY polynomial up to order 12, symmetric in x. The last mirror has a hole for the light, which
lies beside the middle, so the middle ray itself is not blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. The radius cell gives Ry and Rx. Kx and Ky are 0 for all mirrors,
  which is the one line K in the table. The patent prints X2 Y3 for x^2 y^3.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis.

## System

- Object at a distance of 706.281537 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.45.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1). The field of the wafer is
  26 mm in x and 2 mm in y.
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -747.12635, x: -801.662287 | 0 | mirror | mirror 6, half diameter 338.1 |
| 3 | coordinate break |  | -621.018258 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -409.759541, x: -1100.021516 | 0 | mirror | mirror 5, half diameter 73.9 |
| 6 | coordinate break |  | 1713.726505 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: -2173.423913, x: -2128.414553 | 0 | mirror | mirror 4, half diameter 134.8 |
| 9 | coordinate break |  | -776.763139 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 3982.203835, x: 3252.890349 | 0 | mirror | mirror 3, half diameter 124.5 |
| 12 | coordinate break |  | 827.203449 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: 726.983083, x: 931.91793 | 0 | mirror | mirror 2, half diameter 70.3 |
| 15 | coordinate break |  | -1499.476236 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: 2009.73162, x: 2127.12565 | 0 | mirror | mirror 1, half diameter 279.5 |
| 18 | coordinate break |  | 1850.012819 |  |  |
| 19 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^1 | -2.454346E-08 | -1.109492E-06 | -1.357619E-08 | -3.184366E-08 | -1.796811E-06 | -8.420255E-09 |
| x^0 y^3 | 2.015085E-09 | -8.488218E-07 | -2.650922E-08 | -6.898797E-08 | -4.886282E-07 | -3.320462E-09 |
| x^4 y^0 | -3.021203E-11 | -2.195513E-09 | 8.241807E-12 | 6.561124E-13 | 1.713736E-09 | 1.871677E-12 |
| x^2 y^2 | -3.554874E-11 | -8.712265E-09 | 2.559437E-11 | -2.674776E-12 | -1.304012E-09 | 3.054135E-12 |
| x^0 y^4 | -1.280832E-11 | -5.236056E-09 | 2.476158E-11 | 3.961508E-12 | -2.385370E-09 | -6.954573E-13 |
| x^4 y^1 | -3.171192E-14 | -1.020671E-11 | -8.632228E-15 | 6.304204E-16 | -1.399176E-11 | -1.325883E-15 |
| x^2 y^3 | -1.862728E-14 | -1.603489E-11 | -2.318963E-14 | 8.164395E-15 | 1.483946E-11 | 3.678063E-16 |
| x^0 y^5 | 6.916264E-15 | 6.607051E-12 | -1.314948E-14 | 1.961173E-14 | 1.580676E-11 | 3.331380E-15 |
| x^6 y^0 | -5.415140E-17 | -1.401335E-14 | 3.394312E-18 | 2.811769E-18 | 1.172239E-14 | 4.821276E-19 |
| x^4 y^2 | -1.234771E-16 | -7.266192E-14 | -5.619772E-19 | -5.153074E-17 | -6.011094E-14 | -3.107715E-19 |
| x^2 y^4 | -1.096586E-16 | -5.156501E-14 | 1.430262E-17 | -1.776227E-17 | -1.068179E-13 | -3.704452E-18 |
| x^0 y^6 | -2.673520E-17 | 1.688120E-14 | -2.122419E-17 | 1.354395E-16 | -6.082008E-14 | -6.105630E-18 |
| x^6 y^1 | -5.243813E-20 | -7.353344E-17 | 5.018307E-21 | 2.497298E-20 | -2.936882E-16 | 3.369984E-22 |
| x^4 y^3 | -7.137648E-20 | -7.906192E-17 | -4.423251E-20 | -5.462271E-20 | 3.891629E-16 | 9.757633E-22 |
| x^2 y^5 | -1.163719E-20 | 2.474240E-16 | -9.250079E-20 | 2.688400E-19 | 9.228817E-16 | 2.755628E-21 |
| x^0 y^7 | 9.940213E-21 | 1.486653E-16 | -1.392298E-18 | -2.263192E-18 | 1.631708E-16 | 4.127315E-21 |
| x^8 y^0 | -9.533542E-23 | -9.638021E-20 | -2.030684E-23 | -4.792429E-23 | 3.144263E-19 | -1.325834E-24 |
| x^6 y^2 | -3.045862E-22 | -5.265596E-19 | -1.291363E-22 | -1.526217E-22 | -1.342884E-18 | -4.673901E-24 |
| x^4 y^4 | -4.348277E-22 | -7.424507E-19 | -4.263539E-22 | -3.729897E-22 | -4.362225E-18 | -3.275754E-24 |
| x^2 y^6 | -2.435751E-22 | -3.422203E-18 | 1.827204E-21 | -8.541847E-22 | -1.299477E-17 | 1.643580E-23 |
| x^0 y^8 | -7.043380E-23 | -1.935580E-17 | 1.442801E-20 | 6.396588E-21 | -1.053535E-17 | 1.750477E-22 |
| x^8 y^1 | -4.742528E-26 | -1.177943E-21 | -1.664648E-25 | -7.092728E-25 | 3.305303E-21 | -1.313031E-27 |
| x^6 y^3 | -1.369107E-25 | -2.823968E-21 | 2.101807E-25 | -1.282716E-24 | 2.667638E-20 | 2.797377E-27 |
| x^4 y^5 | -4.548720E-26 | -1.316834E-20 | 4.196162E-24 | -4.240499E-24 | 9.154864E-20 | -1.724111E-26 |
| x^2 y^7 | 8.814121E-26 | -8.463671E-20 | 3.405997E-24 | -2.705899E-23 | 1.184935E-19 | -1.191188E-25 |
| x^0 y^9 | 8.373042E-26 | -4.085067E-20 | 6.796008E-23 | 1.345048E-22 | 1.551435E-19 | -1.476253E-25 |
| x^10 y^0 | -7.611153E-29 | -1.979769E-24 | 3.997219E-28 | 1.126502E-27 | -2.362931E-23 | 1.533682E-29 |
| x^8 y^2 | -4.212830E-28 | -1.552556E-23 | 1.362516E-28 | -1.132624E-27 | -1.450686E-22 | 7.999105E-29 |
| x^6 y^4 | -8.363990E-28 | -3.475342E-23 | 1.437267E-26 | 1.585607E-26 | -2.582289E-22 | 7.672918E-29 |
| x^4 y^6 | -8.149050E-28 | -1.262575E-22 | -1.063518E-26 | -6.865757E-26 | -3.074063E-22 | -3.091263E-29 |
| x^2 y^8 | -6.090593E-28 | 4.012877E-23 | -2.129133E-25 | -1.299032E-25 | 1.085587E-21 | -1.961467E-28 |
| x^0 y^10 | -1.521635E-28 | 1.877412E-21 | -8.336005E-25 | -5.881751E-25 | 1.104056E-21 | -1.571944E-27 |
| x^10 y^1 | -2.531911E-31 | 5.455006E-27 | 8.656423E-31 | 4.682402E-30 | -4.849965E-25 | 3.689890E-33 |
| x^8 y^3 | -7.791539E-31 | 1.193025E-26 | 3.588515E-30 | 2.460768E-29 | -6.641787E-25 | 1.083766E-33 |
| x^6 y^5 | -8.809932E-31 | 7.541422E-26 | -2.514062E-29 | 1.051132E-28 | -1.869656E-24 | 4.205232E-32 |
| x^4 y^7 | -3.726916E-31 | 1.100707E-24 | -1.038336E-28 | 3.592851E-28 | -5.760368E-24 | 2.312477E-31 |
| x^2 y^9 | -2.040298E-31 | 1.033304E-23 | -1.027341E-28 | 8.346401E-28 | -8.590000E-24 | 1.413437E-30 |
| x^0 y^11 | -1.710826E-31 | 4.554246E-24 | -1.432802E-27 | -2.768036E-27 | -1.410204E-23 | 9.566551E-31 |
| x^12 y^0 | -5.700041E-34 | 2.625952E-29 | -3.179812E-33 | -1.153792E-32 | 1.754485E-27 | -6.061127E-35 |
| x^10 y^2 | -2.542158E-33 | 3.128382E-28 | 1.122020E-32 | 3.986834E-32 | 6.106965E-27 | -4.321193E-34 |
| x^8 y^4 | -6.046512E-33 | 4.087792E-28 | -5.358173E-32 | 7.866692E-32 | 1.101733E-26 | -6.320508E-34 |
| x^6 y^6 | -8.021967E-33 | 1.243796E-27 | -4.058429E-31 | 1.830034E-31 | 3.544504E-26 | -1.244963E-34 |
| x^4 y^8 | -5.760053E-33 | 1.498638E-26 | 1.518722E-30 | 5.287072E-30 | 3.635412E-26 | 5.651084E-34 |
| x^2 y^10 | -1.003353E-33 | 7.425038E-27 | 6.410781E-30 | 6.104701E-30 | -9.300116E-26 | 1.252693E-33 |
| x^0 y^12 | 4.349930E-34 | -2.325684E-26 | 1.822417E-29 | 1.696503E-29 | -4.027101E-26 | 6.415800E-34 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -0.189603 | 5.726793 | 0 | 0 | decenter first |
| 3 | 0 | 0.189603 | -5.726793 | 0 | 0 | tilts first |
| 4 | 0 | 125.576102 | 5.889221 | 0 | 0 | decenter first |
| 6 | 0 | -125.576102 | -5.889221 | 0 | 0 | tilts first |
| 7 | 0 | 114.379416 | 7.853088 | 0 | 0 | decenter first |
| 9 | 0 | -114.379416 | -7.853088 | 0 | 0 | tilts first |
| 10 | 0 | 327.409628 | 1.142571 | 0 | 0 | decenter first |
| 12 | 0 | -327.409628 | -1.142571 | 0 | 0 | tilts first |
| 13 | 0 | 514.301212 | -2.284343 | 0 | 0 | decenter first |
| 15 | 0 | -514.301212 | 2.284343 | 0 | 0 | tilts first |
| 16 | 0 | 762.908993 | 0.133649 | 0 | 0 | decenter first |
| 18 | 0 | -762.908993 | -0.133649 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 4 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask |  | 0.1125 |  | 0.001 | printed | calculated from the printed values at the wafer |

## Printed but not compared

- The half diameters of the mirrors: in the remarks. The wavefront and distortion, where the patent
  gives them: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.054 um (rms) in the middle of the field and within 0.067 um at its edges and corners. At
  the wafer that is 0.014 um and 0.017 um. The magnification comes out as 1/4.000 in x and 1/4.000
  in y, the middle ray meets the mask 1054.902 mm beside the middle of the field on the wafer.
- The patent prints the turns with the other sign: with the printed sign there is no picture, with
  the other sign it is sharp.
- The table does not say where the mask lies in y. It was found by tracing.
