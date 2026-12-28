# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.5

- lens: US9298100B2/figure-11
- source: US9298100B2
- example: FIG. 11, tables 5 and 6
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.5
- magnification: 0.125
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, eight times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system". The mirrors are XY polynomials
up to order 10, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the
light, so the middle of the light cone is blocked.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -5.767 of mirror 1
  is a tilt about x of +5.767 here, and so on.

## System

- Object at a distance of 1014.317 from surface 1.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 109.23), (52, 109.23), (0, 105.23), (0, 113.23).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -6 deg.
- Stop: the patent puts it at mirror 2, surface 5. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -2704.152 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -814.317 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 531.833 | 0 | mirror | mirror 2, stop here |
| 6 | coordinate break |  | 935.139 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 491.748 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -718.533 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 870.221 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1263.419 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 245.485 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -424.886 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 495.477 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 444.861 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 1.144605E+01 | -9.050341E-01 | -1.089239E+00 | -6.248739E-01 | 2.948620E+00 | 1.091603E-01 |
| x^2 y^0 | 2.857150E-04 | -5.920234E-04 | -2.610462E-04 | -1.368396E-04 | -4.475618E-04 | 1.730506E-05 |
| x^0 y^2 | 9.176083E-05 | -8.321210E-04 | -7.892918E-04 | -2.573840E-04 | -4.405714E-04 | 1.563424E-05 |
| x^2 y^1 | 7.455682E-07 | -9.307510E-09 | 4.809832E-08 | 3.116002E-08 | 4.341012E-09 | -3.269435E-09 |
| x^0 y^3 | 4.605832E-08 | -1.943924E-07 | -2.212409E-07 | 7.169569E-09 | -4.274845E-07 | -4.266065E-09 |
| x^4 y^0 | -3.659110E-10 | -1.644174E-11 | 8.510237E-10 | 1.713005E-11 | 2.190981E-09 | 1.081076E-11 |
| x^2 y^2 | -1.689952E-09 | -3.435735E-10 | 6.957800E-12 | -9.146320E-12 | -5.946668E-09 | 2.690241E-11 |
| x^0 y^4 | -2.561746E-10 | -6.556489E-10 | 1.590530E-10 | 3.880664E-13 | -1.024229E-08 | -1.427930E-12 |
| x^4 y^1 | -3.302144E-12 | -1.451447E-13 | -3.859663E-12 | 4.923124E-14 | -2.729947E-11 | -2.149830E-14 |
| x^2 y^3 | -2.296129E-12 | 2.463662E-13 | 4.902075E-12 | 4.230604E-14 | -2.255029E-11 | 5.867643E-15 |
| x^0 y^5 | 4.869118E-13 | 2.042378E-12 | -5.901335E-13 | -2.503638E-15 | -1.535539E-11 | 1.362505E-14 |
| x^6 y^0 | 2.532299E-14 | 3.607331E-16 | -3.635906E-15 | -1.910942E-17 | 5.572070E-14 | 1.020771E-17 |
| x^4 y^2 | 1.050746E-14 | 3.556935E-15 | 6.819544E-14 | 1.635726E-16 | 4.514505E-13 | 3.413101E-17 |
| x^2 y^4 | 2.215727E-14 | 8.029448E-15 | -1.161921E-14 | -1.548212E-17 | -4.560072E-13 | -1.111206E-17 |
| x^0 y^6 | -9.649794E-16 | 7.587037E-15 | 4.555774E-16 | 1.222675E-17 | -3.875470E-13 | -2.539409E-17 |
| x^6 y^1 | -1.936844E-16 | -4.478100E-19 | 9.189317E-17 | 3.837055E-19 | -3.689123E-15 | -6.718113E-20 |
| x^4 y^3 | 5.354672E-17 | 1.140666E-17 | -4.339139E-16 | 2.254755E-19 | -3.854918E-15 | 7.351666E-20 |
| x^2 y^5 | -3.646598E-17 | 3.260549E-17 | -2.644153E-17 | -8.425001E-20 | 9.184510E-16 | 1.186287E-19 |
| x^0 y^7 | 6.063079E-19 | 9.615056E-17 | 1.324974E-18 | -1.850786E-21 | -2.798829E-15 | 6.587133E-20 |
| x^8 y^0 | 5.617315E-19 | 1.744698E-21 | 8.327575E-19 | 2.970358E-21 | 4.324289E-18 | 5.187555E-23 |
| x^6 y^2 | 5.094397E-19 | 3.594344E-20 | -9.344050E-19 | 2.069107E-21 | 4.500525E-17 | 3.412692E-23 |
| x^4 y^4 | -2.079112E-19 | 1.260510E-19 | 1.229358E-18 | -7.743007E-23 | -2.240628E-17 | 6.720118E-23 |
| x^2 y^6 | -1.595633E-20 | 1.627768E-19 | -2.763971E-20 | 1.708991E-22 | -4.013864E-17 | 2.519384E-23 |
| x^0 y^8 | 1.940634E-21 | 4.827783E-19 | 5.031625E-21 | -1.299209E-23 | -6.317984E-18 | -9.073694E-23 |
| x^8 y^1 | -3.793003E-21 | 2.116730E-23 | -7.801057E-21 | 1.432927E-23 | -4.043104E-19 | -8.431854E-26 |
| x^6 y^3 | -6.345560E-22 | 2.804678E-22 | 4.289367E-21 | 2.349972E-24 | -4.743148E-19 | 5.385876E-25 |
| x^4 y^5 | -1.925796E-22 | 9.316727E-22 | -1.053643E-21 | -3.225767E-25 | 1.860041E-19 | 1.381096E-24 |
| x^2 y^7 | 8.214685E-23 | 2.388724E-21 | 8.375537E-22 | 2.766796E-25 | 1.013965E-19 | 1.617787E-24 |
| x^0 y^9 | 1.703546E-24 | 4.526481E-21 | -2.966098E-23 | 1.800745E-26 | 3.422243E-22 | 6.810995E-25 |
| x^10 y^0 | 1.991274E-24 | 5.335545E-26 | 1.741970E-24 | 7.205669E-28 | 0 | -5.791957E-28 |
| x^8 y^2 | 6.491228E-24 | 1.977752E-24 | 1.571441E-23 | 1.716942E-26 | 0 | -1.179271E-26 |
| x^6 y^4 | 4.259954E-25 | 7.623140E-24 | -1.086567E-23 | 0 | 0 | -1.124411E-26 |
| x^4 y^6 | 8.190088E-25 | 1.642262E-23 | -1.531617E-24 | 0 | 0 | -6.908146E-27 |
| x^2 y^8 | -3.305040E-26 | 2.718356E-23 | -1.734683E-24 | 4.000570E-29 | 0 | -4.575592E-27 |
| x^0 y^10 | -5.699224E-27 | 2.657964E-23 | 5.982496E-26 | 4.841412E-30 | 0 | -1.211899E-27 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -262.562 | 5.767 | 0 | 0 | decenter first |
| 3 | 0 | 262.562 | -5.767 | 0 | 0 | tilts first |
| 4 | 0 | -14.529 | 4.073 | 0 | 0 | decenter first |
| 6 | 0 | 14.529 | -4.073 | 0 | 0 | tilts first |
| 7 | 0 | -294.373 | -2.602 | 0 | 0 | decenter first |
| 9 | 0 | 294.373 | 2.602 | 0 | 0 | tilts first |
| 10 | 0 | 184.266 | 13.391 | 0 | 0 | decenter first |
| 12 | 0 | -184.266 | -13.391 | 0 | 0 | tilts first |
| 13 | 0 | -286.525 | -0.685 | 0 | 0 | decenter first |
| 15 | 0 | 286.525 | 0.685 | 0 | 0 | tilts first |
| 16 | 0 | -283.609 | -0.041 | 0 | 0 | decenter first |
| 18 | 0 | 283.609 | 0.041 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 393 | mm | 1.18 | printed | text |
| len | distance between mask and wafer | along z | 1700 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 4.9 um (rms) in the middle of the field, and within 5.1 um at its edges and corners. At the
  wafer that is 0.61 um and 0.64 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
