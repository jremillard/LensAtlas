# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.4, second design

- lens: US8194230B2/table-14
- source: US8194230B2
- example: table 14 and 14A
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.4
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Projection objective and projection exposure apparatus
including the same". The mirrors are XY polynomials up to order 10, symmetric in x, and each is
shifted and tilted. The light turns inwards at the third mirror, unlike in the first design.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -8.868 is a tilt
  about x of +8.868 here, and so on.

## System

- Object at a distance of 793.452 from surface 1.
- Numerical aperture at the object 0.1.
- Fields, object height in mm as (x, y): (0, 40). The patent does not print where the field lies:
  see Notes.
- The middle of the light cone at the object is tilted: its slope angle in y is about -7 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -652.351 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -533.717 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -459.234 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 946.263 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -1711.458 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -789.999 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 1814.404 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1037.812 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 310.131 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -304.837 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 407.712 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 349.882 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -5.917992E-01 | 1.401977E+00 | -1.852312E+00 | 3.134672E+00 | 1.276852E+00 | 2.162747E-01 |
| x^0 y^1 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^2 y^0 | 2.486175E-04 | 6.462590E-04 | 8.097144E-05 | 3.683589E-05 | -5.694587E-04 | 1.127522E-05 |
| x^0 y^2 | 1.796052E-04 | -1.218131E-05 | -3.272168E-05 | -7.479058E-05 | -3.798909E-04 | 5.142215E-05 |
| x^2 y^1 | -3.704365E-08 | -3.061838E-06 | 1.166808E-07 | 1.073313E-07 | 3.054784E-06 | -1.901527E-08 |
| x^0 y^3 | -8.473076E-09 | -4.336504E-06 | -6.831514E-08 | -2.680850E-08 | 1.944165E-06 | 2.077407E-09 |
| x^4 y^0 | 1.525482E-11 | 2.440415E-10 | -2.839993E-11 | -8.352784E-11 | 1.477727E-09 | -1.231925E-10 |
| x^2 y^2 | 4.909383E-11 | 1.819997E-09 | -2.639958E-11 | -7.953809E-11 | 1.884598E-08 | -4.030921E-11 |
| x^0 y^4 | 7.241758E-11 | -1.924132E-08 | -1.611187E-10 | -1.805904E-10 | 2.829058E-09 | -6.788132E-11 |
| x^4 y^1 | -3.944773E-14 | -3.384346E-12 | 4.634420E-14 | 1.089774E-13 | 4.746215E-11 | 7.092901E-15 |
| x^2 y^3 | -2.485019E-13 | -1.985647E-10 | -1.749321E-13 | 2.706968E-13 | 1.878106E-10 | 7.623271E-14 |
| x^0 y^5 | -6.222758E-14 | 1.546404E-10 | -7.306272E-14 | 1.121470E-13 | 2.713089E-11 | 1.059625E-13 |
| x^6 y^0 | -2.853060E-17 | 1.499373E-14 | -3.327224E-16 | -3.396117E-16 | 1.122966E-13 | -7.141998E-16 |
| x^4 y^2 | 5.428060E-17 | -4.560639E-13 | -2.729510E-17 | 1.958645E-17 | 4.975385E-13 | -1.157245E-15 |
| x^2 y^4 | 9.034205E-16 | 4.633694E-13 | -4.803414E-16 | 4.337124E-16 | 9.650331E-13 | -6.079561E-16 |
| x^0 y^6 | 9.726812E-16 | -1.567936E-12 | -9.119915E-19 | 3.224937E-16 | -4.013641E-13 | -1.910957E-16 |
| x^6 y^1 | 7.541120E-20 | -5.491590E-16 | -3.248735E-18 | -4.999870E-18 | 1.809992E-15 | 1.533677E-19 |
| x^4 y^3 | -7.407407E-19 | 1.626025E-15 | -4.175176E-19 | -1.121906E-18 | 4.277794E-15 | 7.709209E-19 |
| x^2 y^5 | -3.053897E-18 | -1.459850E-15 | -5.190383E-19 | 9.702383E-19 | 5.157566E-15 | 9.414679E-19 |
| x^0 y^7 | -1.167661E-17 | 1.377526E-14 | -3.283791E-21 | 9.398678E-20 | -3.053184E-15 | 3.954522E-19 |
| x^8 y^0 | -1.128385E-22 | -2.091289E-19 | -1.560172E-21 | -2.941200E-21 | 2.054965E-18 | -3.788563E-21 |
| x^6 y^2 | -2.424101E-21 | -5.485841E-18 | -1.205060E-20 | -3.188366E-20 | 8.911569E-18 | -9.560288E-21 |
| x^4 y^4 | 4.347588E-22 | -3.722786E-17 | -1.249304E-21 | -8.368608E-21 | 1.007777E-17 | -8.789392E-21 |
| x^2 y^6 | 2.577199E-21 | -2.687589E-17 | -2.354061E-22 | 8.597809E-22 | 1.143993E-17 | -3.545101E-21 |
| x^0 y^8 | 5.215288E-20 | -7.369037E-17 | -4.229309E-23 | -6.689468E-22 | -7.499429E-18 | -1.703637E-21 |
| x^8 y^1 | 7.792174E-25 | 0.000000E+00 | -7.813621E-24 | -2.516130E-23 | 0.000000E+00 | 8.396981E-25 |
| x^6 y^3 | 8.992421E-24 | 0.000000E+00 | -1.921637E-23 | -8.262460E-23 | 0.000000E+00 | 4.664369E-24 |
| x^4 y^5 | -4.714974E-25 | 0.000000E+00 | -1.610571E-24 | -1.778199E-23 | 0.000000E+00 | 9.398752E-24 |
| x^2 y^7 | 6.059892E-24 | 0.000000E+00 | 3.848059E-26 | 1.222213E-24 | 0.000000E+00 | 1.042278E-23 |
| x^0 y^9 | -8.700880E-23 | 0.000000E+00 | 6.368781E-27 | -2.288415E-25 | 0.000000E+00 | 7.789109E-24 |
| x^10 y^0 | 0.000000E+00 | 0.000000E+00 | -5.411923E-27 | -1.603639E-26 | 0.000000E+00 | -3.929816E-26 |
| x^8 y^2 | 0.000000E+00 | 0.000000E+00 | -8.609679E-27 | -4.538477E-26 | 0.000000E+00 | -1.453997E-25 |
| x^6 y^4 | 0.000000E+00 | 0.000000E+00 | -1.127835E-26 | -7.710579E-26 | 0.000000E+00 | -1.839705E-25 |
| x^4 y^6 | 0.000000E+00 | 0.000000E+00 | -8.495275E-28 | -1.413945E-26 | 0.000000E+00 | -8.230974E-26 |
| x^2 y^8 | 0.000000E+00 | 0.000000E+00 | 4.740792E-29 | 1.022008E-27 | 0.000000E+00 | -8.755646E-27 |
| x^0 y^10 | 0.000000E+00 | 0.000000E+00 | 1.728076E-29 | 1.964912E-28 | 0.000000E+00 | -7.204080E-27 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -144.660 | 8.868 | 0 | 0 | decenter first |
| 3 | 0 | 144.660 | -8.868 | 0 | 0 | tilts first |
| 4 | 0 | -98.223 | 16.235 | 0 | 0 | decenter first |
| 6 | 0 | 98.223 | -16.235 | 0 | 0 | tilts first |
| 7 | 0 | 42.173 | -1.500 | 0 | 0 | decenter first |
| 9 | 0 | -42.173 | 1.500 | 0 | 0 | tilts first |
| 10 | 0 | -14.449 | 3.658 | 0 | 0 | decenter first |
| 12 | 0 | 14.449 | -3.658 | 0 | 0 | tilts first |
| 13 | 0 | 2.986 | 7.600 | 0 | 0 | decenter first |
| 15 | 0 | -2.986 | -7.600 | 0 | 0 | tilts first |
| 16 | 0 | -10.929 | 1.635 | 0 | 0 | decenter first |
| 18 | 0 | 10.929 | -1.635 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.005 | printed | text, demagnification 4x |
| na | numerical aperture at the image |  | 0.4 |  | 0.004 | printed | text |
| path | length of the light path, object to image | middle of the field | 4762 | mm | 2 | printed | text, optical path length |

## Printed but not compared

- The error of the wavefront, the distortion, angles of incidence, coatings and the deviation from
  the best-fit spheres: see the PDF and text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Between the object heights y = 35 and 50 mm the rays of the full cone meet within 2 um
  (rms), and the path is 4761.3 to 4763.1 mm long. NA at the image is 0.400, the magnification
  0.250. The patent promises an error of the wavefront of 0.04 wavelengths, so the picture should be
  sharper. The printed tilts are rounded to 0.001 deg, and that is enough to explain it: a turn of
  mirror 3 by 0.0006 deg brings the spot down to 0.1 um. In the text of the patent office, Y8 of
  mirror 6 has two minus signs. On the printed page it is -1.703637E-21, as here.
- The sign of the turn and the place of the field were found by tracing. With the printed sign of
  the turn there is no picture.
