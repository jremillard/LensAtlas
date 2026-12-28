# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.32, without intermediate image, 1000 mm long

- lens: US9304408B2/figure-4
- source: US9304408B2
- example: FIG. 4, tables 3 and 4
- type: lithography, mirrors
- elements: 6
- surfaces: biconic with XY polynomial, mirror, decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.32
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Projection objective for microlithography". The mirrors
are biconic surfaces with an XY polynomial up to order 6, symmetric in x. They are shifted in y but
not tilted. There is no picture in between, so the light meets each mirror at small angles.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. The radius cell gives Ry and Rx. The patent prints RDY, RDX for the
  radii, CCY, CCX for the conic constants, and the powers of x and y as two numbers "j" and "i-j".
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y on its own. The next vertex follows along the common axis.

## System

- Object at a distance of 636.883689 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.32.
- Fields, object height in mm as (x, y): (0, 0), (13, 0), (0, -1), (0, 1). The patent does not print
  the size of the field, this one is a choice.
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -1024.300000, x: -1051.200000 | 0 | mirror | mirror 6 |
| 3 | coordinate break |  | -584.268871 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -1035.900000, x: -1101.300000 | 0 | mirror | mirror 5 |
| 6 | coordinate break |  | 649.268844 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 1665.900000, x: 1372.000000 | 0 | mirror | mirror 4 |
| 9 | coordinate break |  | -689.518581 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 1238.200000, x: 1414.200000 | 0 | mirror | mirror 3 |
| 12 | coordinate break |  | 635.140406 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -3684.400000, x: -3506.300000 | 0 | mirror | mirror 2 |
| 15 | coordinate break |  | -438.983578 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: 167.705178, x: 408.126726 | 0 | mirror | mirror 1 |
| 18 | coordinate break |  | 792.496449 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| Kx | 0.739924 | 2.951155 | 1.926620 | 0.119482 | 0.415150 | -0.994641 |
| Ky | 0.715756 | 2.617124 | 9.138623 | -0.000012 | -0.001235 | -1.001961 |
| x^0 y^1 | -7.576779E-04 | -2.179019E-03 | 2.014437E-01 | 1.047982E-02 | -1.767860E-01 | -2.378224E-04 |
| x^2 y^0 | -3.738732E-05 | 4.431389E-04 | 2.109164E-04 | 2.196150E-05 | 5.073838E-04 | -1.003186E-03 |
| x^0 y^2 | -4.247383E-05 | 4.560760E-04 | 4.684147E-04 | 7.186632E-07 | 5.272916E-04 | -2.870643E-03 |
| x^2 y^1 | 9.295774E-10 | -1.644268E-08 | 1.447739E-09 | 4.040466E-09 | -3.957421E-08 | -3.511331E-09 |
| x^0 y^3 | -2.890724E-09 | -2.950490E-08 | 3.484838E-09 | 9.100125E-09 | 8.058238E-09 | -1.211650E-07 |
| x^4 y^0 | -7.975116E-13 | 2.263165E-11 | -1.165581E-24 | 5.634656E-12 | 7.959552E-25 | -7.010621E-11 |
| x^2 y^2 | -5.165327E-12 | 1.778578E-11 | 4.175896E-13 | -2.298266E-14 | -7.112502E-13 | -5.812898E-12 |
| x^0 y^4 | 3.661841E-13 | 1.964554E-12 | 7.119405E-12 | -4.645176E-13 | 6.827653E-13 | -4.637999E-13 |
| x^4 y^1 | -7.996231E-16 | 1.279827E-14 | 5.269322E-14 | 9.046464E-16 | -2.253930E-13 | -1.913197E-13 |
| x^2 y^3 | 2.111768E-15 | 6.648394E-14 | -2.420761E-14 | -2.605868E-16 | 1.303253E-13 | 6.243649E-16 |
| x^0 y^5 | -1.722248E-15 | -2.265488E-14 | -2.012170E-14 | -1.673891E-15 | 1.567942E-15 | 4.280774E-16 |
| x^6 y^0 | -5.045304E-19 | 2.095952E-17 | -3.454027E-16 | -2.618503E-18 | -2.326019E-16 | -5.399656E-17 |
| x^4 y^2 | 5.124801E-18 | 4.287989E-17 | 1.557629E-16 | 4.839689E-18 | -2.314170E-16 | -1.237113E-16 |
| x^2 y^4 | 6.369116E-18 | -1.642439E-17 | -1.050420E-15 | -6.947211E-18 | 1.309455E-16 | 1.580174E-19 |
| x^0 y^6 | -1.032383E-18 | -2.118969E-17 | -2.742748E-17 | -4.314040E-18 | -5.879379E-18 | 6.222451E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -127.232050 | 0 | 0 | 0 | decenter first |
| 3 | 0 | 127.232050 | 0 | 0 | 0 | tilts first |
| 4 | 0 | -127.625397 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 127.625397 | 0 | 0 | 0 | tilts first |
| 7 | 0 | -127.310875 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 127.310875 | 0 | 0 | 0 | tilts first |
| 10 | 0 | -214.759354 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 214.759354 | 0 | 0 | 0 | tilts first |
| 13 | 0 | -160.525812 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 160.525812 | 0 | 0 | 0 | tilts first |
| 16 | 0 | -161.853347 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 161.853347 | 0 | 0 | 0 | tilts first |
| 19 | 0 | -978.074419 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | -4 |  | 0.02 | printed | text |
| nao | numerical aperture at the mask |  | 0.08 |  | 0.001 | printed | calculated from the printed values at the wafer |
| ois | distance in y between the middles of the fields on the wafer and on the mask | middle ray | 978 | mm | 0.6 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 6 | deg | 0.05 | printed | text, for the design of figure 2, and true for all three |
| len | distance between mask and wafer | along z | 1000 | mm | 2 | printed | text |

## Printed but not compared

- The spread of the angles of incidence on each mirror, for the design of figure 2. The wavefront
  and distortion, where the patent gives them: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 36 um (rms) in the middle of the field and within 36 um at its edges and corners. At the
  wafer that is 8.9 um and 9 um. The magnification comes out as 1/4.000 in x and 1/4.000 in y, the
  middle ray meets the mask 978.080 mm beside the middle of the field on the wafer.
- The text of the patent links these tables to another figure. The length of about 1000 mm and the
  shift of 978 mm between the fields, printed in the text, show that they belong to figure 4.
- The rays miss in proportion to the numerical aperture, as if the mask were slightly out of place.
  The printed radii and coefficients are rounded, which may be the reason.
- The heading of the table says "distance from the preceding surface". The numbers only fit as
  distances to the next surface.
