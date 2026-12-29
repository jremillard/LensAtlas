# Projection optics for extreme ultraviolet lithography, 8 freeform mirrors, 4x, for a field with a concave edge

- lens: US9182578B2/table-7
- source: US9182578B2
- example: tables 7 and 8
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
use only the part beside it. This is the second version of the system in figure 8, for the field in
figure 11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is printed as 0 for all
  mirrors. That can only mean 1, so it changes nothing.
- The mirrors are not shifted or turned. They are pieces cut from surfaces around one common axis,
  and the light uses only the part beside it.

## System

- Object at a distance of 1098.663 from surface 1.
- Numerical aperture at the object 0.125. The patent does not print the numerical aperture. 0.5 at
  the wafer, so 0.125 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 320). The field of the patent is a field with a concave
  edge, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -8.92 deg.
- Stop: the patent puts it at mirror 2, surface 2. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 151450.717 | -949.237 | mirror | mirror 1 |
| 2 | XY polynomial | 2160.654 | 992.757 | mirror | mirror 2, stop here |
| 3 | XY polynomial | 3646.803 | -955.941 | mirror | mirror 3 |
| 4 | XY polynomial | 2784.016 | 1578.502 | mirror | mirror 4 |
| 5 | XY polynomial | -737.402 | -137.176 | mirror | mirror 5 |
| 6 | XY polynomial | -1009.006 | 299.406 | mirror | mirror 6 |
| 7 | XY polynomial | 393.566 | -480.894 | mirror | mirror 7 |
| 8 | XY polynomial | 587.810 | 543.188 | mirror | mirror 8 |
| 9 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 3 | surface 4 | surface 5 | surface 6 | surface 7 | surface 8 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 8.554780E-06 | -1.543809E-07 | 2.213783E-06 | -1.005638E-06 | 3.410084E-06 | -8.695784E-06 | -2.876830E-05 | -6.263620E-06 |
| x^0 y^2 | 8.120223E-07 | 1.171410E-06 | -6.548621E-08 | -1.594793E-06 | 3.127555E-07 | 1.606617E-06 | 2.353176E-05 | -6.622184E-06 |
| x^2 y^1 | -7.450853E-08 | -1.499406E-08 | -8.569240E-08 | 2.190765E-09 | 9.354598E-09 | -1.152831E-07 | 7.297341E-08 | 8.371398E-09 |
| x^0 y^3 | -1.925399E-08 | 9.107231E-09 | -4.928303E-09 | 1.129958E-08 | -1.078448E-08 | -1.060073E-09 | -1.568711E-07 | 1.057317E-08 |
| x^4 y^0 | 1.440776E-10 | -6.059890E-12 | -3.287590E-10 | -1.288225E-10 | 2.604129E-10 | 1.519230E-09 | 2.181383E-09 | -4.873684E-12 |
| x^2 y^2 | 6.231957E-10 | -2.403991E-11 | -6.313372E-10 | -5.229846E-11 | 2.586841E-10 | 1.770169E-10 | 2.850821E-09 | 7.905163E-12 |
| x^0 y^4 | 3.537330E-11 | -3.048282E-12 | -1.453140E-10 | -3.242838E-11 | 1.888099E-11 | 2.992394E-11 | 3.206779E-09 | 1.141589E-11 |
| x^4 y^1 | -5.011396E-13 | -4.506499E-14 | 9.913700E-14 | -6.482216E-13 | 2.230002E-12 | 1.657028E-11 | -2.414645E-12 | -1.806345E-14 |
| x^2 y^3 | -3.185489E-12 | -6.282614E-14 | -3.784334E-13 | 1.419864E-13 | 8.574632E-14 | 5.048168E-13 | -2.526570E-11 | -1.521113E-14 |
| x^0 y^5 | 1.803300E-13 | -2.087759E-14 | 3.977186E-13 | 5.596385E-14 | -1.855619E-14 | -1.731695E-13 | -1.539652E-11 | -2.069372E-14 |
| x^6 y^0 | 3.345812E-16 | 4.328165E-20 | 1.982991E-16 | 5.076841E-16 | 2.932857E-15 | 1.023217E-13 | 5.292033E-14 | 2.308661E-17 |
| x^4 y^2 | 3.142979E-15 | -6.499339E-17 | -5.749019E-17 | -2.801087E-15 | 1.305315E-14 | 5.651894E-14 | 2.349602E-13 | 5.768984E-17 |
| x^2 y^4 | 1.728540E-14 | -4.598995E-17 | -4.283075E-15 | -2.850273E-16 | 1.080595E-15 | -1.473143E-15 | -7.882243E-14 | 6.467355E-17 |
| x^0 y^6 | 5.076059E-16 | -3.616405E-17 | -4.967646E-16 | -5.101384E-17 | 4.298097E-18 | 8.412346E-16 | -1.062873E-13 | 4.889936E-17 |
| x^6 y^1 | -6.397309E-18 | 9.149087E-21 | 8.017495E-19 | 3.643528E-18 | 3.993301E-17 | 1.372061E-15 | 1.863089E-16 | 2.026168E-20 |
| x^4 y^3 | -2.504242E-17 | 1.415321E-19 | 7.739262E-18 | -4.922536E-18 | 5.285250E-17 | 4.377383E-17 | 1.688749E-15 | 1.590422E-19 |
| x^2 y^5 | -5.980798E-17 | 1.878840E-19 | -1.283174E-17 | -4.702057E-19 | 7.865882E-18 | -2.370242E-17 | 4.143261E-16 | 4.641772E-20 |
| x^0 y^7 | -4.312324E-18 | 4.189615E-20 | -2.771730E-18 | -7.555197E-20 | -2.061308E-20 | 1.119571E-18 | -1.276530E-15 | -2.472422E-20 |
| x^8 y^0 | -2.520482E-22 | -3.879962E-24 | 7.116653E-22 | -3.894819E-21 | 5.363802E-19 | 2.783147E-18 | 2.069767E-18 | 1.012135E-22 |
| x^6 y^2 | 7.716294E-20 | 3.407605E-23 | 2.818904E-20 | 3.280275E-22 | 2.339470E-19 | 7.044881E-18 | 1.517395E-18 | 2.923146E-22 |
| x^4 y^4 | 1.328360E-19 | 5.015290E-22 | 7.062420E-20 | -5.456486E-21 | 1.230249E-19 | 3.458847E-19 | 1.111473E-17 | 7.776772E-22 |
| x^2 y^6 | 1.234853E-19 | 3.557002E-22 | -1.567766E-20 | -7.080502E-22 | 1.620718E-20 | -2.033613E-20 | 2.607999E-17 | 8.229671E-22 |
| x^0 y^8 | 8.229993E-21 | 7.780181E-23 | -2.755472E-21 | -1.943559E-22 | 5.094072E-22 | 1.826681E-22 | -2.288776E-18 | 3.569996E-22 |
| x^8 y^1 | -6.143580E-23 | 1.286995E-25 | 3.422400E-24 | -2.501603E-23 | 2.673097E-21 | 2.202888E-20 | -7.346261E-21 | 2.539059E-25 |
| x^6 y^3 | -3.914329E-22 | 3.904601E-25 | 1.111206E-22 | -3.092891E-23 | 6.411960E-22 | 1.619789E-20 | -2.590726E-20 | 5.102646E-25 |
| x^4 y^5 | -3.887424E-22 | -9.987412E-26 | 1.511590E-22 | -5.196706E-24 | 1.084164E-22 | 2.440628E-21 | 6.058006E-21 | 1.963259E-25 |
| x^2 y^7 | -1.586571E-22 | -6.079798E-25 | -3.969459E-23 | -9.886581E-25 | 1.268047E-24 | 1.823770E-22 | 1.560104E-19 | 9.302770E-26 |
| x^0 y^9 | -6.493993E-24 | -4.098504E-25 | -7.501951E-24 | -1.967151E-25 | 1.103157E-25 | -2.047209E-24 | 3.712384E-21 | -1.351840E-25 |
| x^10 y^0 | 3.257116E-26 | 1.001194E-27 | -7.711331E-27 | -3.025683E-27 | -5.931777E-25 | -3.439303E-25 | 1.580347E-23 | 2.017711E-28 |
| x^8 y^2 | 2.368244E-25 | 4.446467E-27 | -7.709779E-27 | -4.021635E-26 | 3.315020E-24 | 4.279624E-23 | 1.445786E-22 | 1.838280E-27 |
| x^6 y^4 | 6.548318E-25 | 9.169817E-27 | 1.093161E-25 | -4.945261E-26 | 6.772854E-25 | 1.438556E-23 | 5.779722E-22 | 5.052149E-27 |
| x^4 y^6 | 4.327394E-25 | 6.490295E-27 | 7.558475E-26 | -7.829256E-27 | -6.434791E-27 | 3.809271E-24 | 8.173745E-22 | 4.926910E-27 |
| x^2 y^8 | 1.060496E-25 | 1.237880E-27 | -6.966565E-26 | -3.154396E-27 | -1.443034E-26 | 3.231595E-25 | 7.173598E-22 | 2.504960E-27 |
| x^0 y^10 | 3.095939E-27 | -5.415966E-28 | -1.480211E-26 | -5.964689E-28 | -3.953343E-28 | -7.332978E-27 | 7.790589E-23 | 4.100235E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots at the wafer: the text prints 0.39618e-4 mm (rms) as the smallest and
  3.932e-4 mm as the largest, and the largest lies outside the used field. The rest is only circles
  in a figure. The wavefront and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.5 meet at the
  mask within 1.5 um (rms) in the middle of the field. At the wafer that is 0.37 um. The
  magnification comes out as 1/4.000 in x and 1/4.000 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
