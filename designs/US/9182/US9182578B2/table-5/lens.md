# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, for a field with a convex edge

- lens: US9182578B2/table-5
- source: US9182578B2
- example: tables 5 and 6
- type: lithography, mirrors
- elements: 8
- surfaces: freeform XY polynomial, mirror
- materials: mirrors
- configurations: 1
- object: finite
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Eight freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and illumination optical system".
The mirrors are XY polynomials up to order 10, symmetric in x. The mirrors have one common axis and
use only the part beside it. This is the first version of the system in figure 8, for the field in
figure 9.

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

- Object at a distance of 1098.330 from surface 1.
- Numerical aperture at the object 0.125. The patent does not print the numerical aperture. 0.5 at
  the wafer, so 0.125 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 320). The field of the patent is a field with a convex
  edge, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -8.92 deg.
- Stop: the patent puts it at mirror 2, surface 2. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 153511.132 | -949.171 | mirror | mirror 1 |
| 2 | XY polynomial | 2160.649 | 992.953 | mirror | mirror 2, stop here |
| 3 | XY polynomial | 3646.180 | -955.841 | mirror | mirror 3 |
| 4 | XY polynomial | 2784.535 | 1576.656 | mirror | mirror 4 |
| 5 | XY polynomial | -737.433 | -137.143 | mirror | mirror 5 |
| 6 | XY polynomial | -1009.074 | 299.414 | mirror | mirror 6 |
| 7 | XY polynomial | 393.502 | -480.902 | mirror | mirror 7 |
| 8 | XY polynomial | 587.807 | 543.183 | mirror | mirror 8 |
| 9 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 3 | surface 4 | surface 5 | surface 6 | surface 7 | surface 8 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 8.706684E-06 | -1.358492E-07 | 2.139546E-06 | -1.247612E-06 | 3.449124E-06 | -7.856936E-06 | -2.921415E-05 | -6.203525E-06 |
| x^0 y^2 | 7.286096E-07 | 1.154149E-06 | -1.869118E-08 | -1.615452E-06 | 4.071531E-07 | 1.614327E-06 | 2.403781E-05 | -6.622373E-06 |
| x^2 y^1 | -7.623198E-08 | -1.456070E-08 | -8.438450E-08 | 1.730158E-09 | 8.947776E-09 | -1.009113E-07 | 7.563272E-08 | 8.392422E-09 |
| x^0 y^3 | -1.941115E-08 | 9.488865E-09 | -5.019599E-09 | 1.115071E-08 | -1.090617E-08 | -1.157762E-09 | -1.592754E-07 | 1.072072E-08 |
| x^4 y^0 | 1.568548E-10 | -6.312509E-12 | -3.242204E-10 | -1.243674E-10 | 2.847887E-10 | 1.014886E-09 | 2.010026E-09 | -3.747419E-12 |
| x^2 y^2 | 6.285002E-10 | -2.472255E-11 | -6.229378E-10 | -5.041593E-11 | 2.524867E-10 | 1.767168E-10 | 3.046468E-09 | 1.381907E-11 |
| x^0 y^4 | 3.456979E-11 | -3.074067E-12 | -1.453307E-10 | -3.200257E-11 | 1.873867E-11 | 3.002758E-11 | 3.183705E-09 | 1.297025E-11 |
| x^4 y^1 | -5.477190E-13 | -5.196812E-14 | 9.020864E-14 | -6.199786E-13 | 2.512952E-12 | 1.196988E-11 | -5.313573E-12 | -2.357534E-14 |
| x^2 y^3 | -3.173999E-12 | -8.414628E-14 | -4.537760E-13 | 1.408892E-13 | 1.159661E-13 | 3.797763E-13 | -2.744864E-11 | -2.373431E-14 |
| x^0 y^5 | 1.864571E-13 | -2.708654E-14 | 4.009072E-13 | 5.531353E-14 | -1.720881E-14 | -1.729597E-13 | -1.483519E-11 | -2.365769E-14 |
| x^6 y^0 | -3.505167E-18 | 4.560936E-18 | 2.066143E-16 | 3.106024E-16 | -3.695290E-15 | 9.158950E-14 | 7.770105E-14 | 2.418435E-17 |
| x^4 y^2 | 2.672277E-15 | -4.795758E-17 | -7.830767E-17 | -2.788023E-15 | 1.291223E-14 | 5.419668E-14 | 2.281940E-13 | 4.852774E-17 |
| x^2 y^4 | 1.697043E-14 | -4.173397E-17 | -4.320480E-15 | -2.955739E-16 | 1.120219E-15 | -1.415448E-15 | -7.883080E-14 | 4.240020E-17 |
| x^0 y^6 | 5.218421E-16 | -3.793159E-17 | -5.017415E-16 | -5.089571E-17 | 2.404681E-18 | 8.278547E-16 | -1.061466E-13 | 4.374604E-17 |
| x^6 y^1 | -5.174777E-18 | 2.473488E-21 | 7.949569E-19 | 2.532443E-18 | 3.807111E-18 | 1.246137E-15 | 1.906811E-16 | -2.696822E-21 |
| x^4 y^3 | -2.311987E-17 | 1.523615E-19 | 9.012916E-18 | -5.104267E-18 | 4.780479E-17 | 1.071977E-16 | 1.519383E-15 | 1.047432E-19 |
| x^2 y^5 | -5.947650E-17 | 2.248632E-19 | -1.142173E-17 | -4.433585E-19 | 7.503896E-18 | -2.332080E-17 | 6.139908E-16 | 1.024270E-20 |
| x^0 y^7 | -4.352516E-18 | 5.056982E-20 | -2.775533E-18 | -7.316439E-20 | -1.925267E-20 | 1.175990E-18 | -1.319640E-15 | -3.368051E-20 |
| x^8 y^0 | 3.769836E-21 | 4.576615E-23 | 3.253920E-22 | -2.665927E-21 | 3.134682E-19 | 2.962326E-18 | 1.143712E-18 | 8.389618E-23 |
| x^6 y^2 | 7.852383E-20 | -2.547129E-23 | 2.281390E-20 | 1.221707E-21 | 2.743401E-19 | 6.429680E-18 | 5.100611E-19 | 2.855117E-22 |
| x^4 y^4 | 1.435929E-19 | 2.671114E-22 | 6.514380E-20 | -5.382327E-21 | 1.191875E-19 | 3.563327E-19 | 7.253233E-18 | 7.381074E-22 |
| x^2 y^6 | 1.262466E-19 | 2.528621E-22 | -1.666109E-20 | -6.785096E-22 | 1.616881E-20 | -1.971328E-20 | 2.931526E-17 | 8.204677E-22 |
| x^0 y^8 | 7.930698E-21 | 7.851768E-23 | -2.791981E-21 | -2.061091E-22 | 5.225335E-22 | 1.011407E-22 | -2.198482E-18 | 3.575178E-22 |
| x^8 y^1 | -7.402832E-23 | 5.594367E-26 | 5.466469E-26 | -1.631974E-23 | 1.506916E-21 | 2.293276E-20 | -4.326969E-21 | 1.202840E-25 |
| x^6 y^3 | -4.195517E-22 | 6.688034E-25 | 6.603642E-23 | -1.789391E-23 | 1.118569E-21 | 1.467902E-20 | -3.093226E-20 | 5.538439E-25 |
| x^4 y^5 | -4.617833E-22 | 5.230063E-25 | 9.545295E-23 | -3.940392E-24 | 1.327918E-22 | 1.602094E-21 | -1.076329E-20 | 3.997040E-25 |
| x^2 y^7 | -1.598117E-22 | -4.016112E-25 | -5.951364E-23 | -1.346733E-24 | 4.101738E-24 | 1.769434E-22 | 2.144228E-19 | 1.918840E-25 |
| x^0 y^9 | -6.986220E-24 | -4.354973E-25 | -7.139628E-24 | -1.781484E-25 | 1.020131E-25 | -2.150294E-24 | 5.684512E-21 | -1.287404E-25 |
| x^10 y^0 | 2.697541E-26 | 8.392558E-28 | -2.763390E-27 | -1.664701E-27 | 3.923565E-25 | 6.456213E-24 | 3.170423E-23 | 3.121999E-28 |
| x^8 y^2 | 2.429468E-25 | 4.354108E-27 | -1.821931E-26 | -2.575227E-26 | 1.713390E-24 | 4.302419E-23 | 2.223254E-22 | 1.706159E-27 |
| x^6 y^4 | 7.263483E-25 | 9.739146E-27 | 2.208093E-26 | -3.205953E-26 | 1.312094E-24 | 1.273800E-23 | 6.044446E-22 | 5.248395E-27 |
| x^4 y^6 | 5.320783E-25 | 7.290240E-27 | -1.577087E-26 | -6.751192E-27 | 2.726007E-26 | 2.332703E-24 | 9.627642E-22 | 5.979725E-27 |
| x^2 y^8 | 9.256738E-26 | 1.662822E-27 | -9.678788E-26 | -3.716723E-27 | -1.054070E-26 | 3.059437E-25 | 1.030150E-21 | 2.977355E-27 |
| x^0 y^10 | 5.515771E-27 | -4.905872E-28 | -1.344000E-26 | -5.402532E-28 | -4.925473E-28 | -6.805779E-27 | 8.505841E-23 | 4.205959E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.40011e-4 mm (rms) as the smallest and
  4.5856e-4 mm as the largest, and the largest lies outside the used field. The rest is only circles
  in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.5 meet at the
  mask within 2.9 um (rms) in the middle of the field. At the wafer that is 0.73 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
