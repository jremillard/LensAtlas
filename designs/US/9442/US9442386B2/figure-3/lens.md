# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.7

- lens: US9442386B2/figure-3
- source: US9442386B2
- example: FIG. 3, tables 4 to 6
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.7
- magnification: 0.125
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, eight times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optics". The mirrors are XY polynomials up to
order 10, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the light,
so the middle of the light cone is blocked.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors here,
  so x and y stay as they are. For mirror 4 the patent prints 0.000000E+00, which cannot be meant:
  one cannot divide by it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -11.890 of mirror 1
  is a tilt about x of +11.890 here, and so on.

## System

- Object at a distance of 947.942 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 109.7), (52, 109.7), (0, 105.7), (0, 113.7).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -6 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -1581.47 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -747.942 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 577.16 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 748.042 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 425.57 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -700.201 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 772.53 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1151.325 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 427.11 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -411.086 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 511.79 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 441.061 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -7.820672E+00 | -9.963966E-01 | -1.359168E+01 | -1.317846E-01 | 6.539022E+00 | 1.788927E-01 |
| x^2 y^0 | 7.587570E-05 | -6.903796E-04 | -3.330612E-04 | -8.115610E-05 | -1.225037E-04 | 2.999865E-05 |
| x^0 y^2 | 7.620672E-05 | -8.754364E-04 | -5.464618E-04 | -9.781130E-05 | -1.047356E-04 | 3.638908E-05 |
| x^2 y^1 | 1.153232E-07 | -7.509815E-08 | -4.096239E-07 | 1.544335E-07 | 1.068382E-08 | 4.909126E-09 |
| x^0 y^3 | -2.680004E-08 | -4.779986E-07 | 4.267754E-07 | 6.372208E-08 | 1.112727E-07 | 4.922187E-09 |
| x^4 y^0 | -2.136263E-10 | 5.210128E-12 | 4.314907E-08 | -3.473595E-11 | -1.398301E-09 | 6.124286E-12 |
| x^2 y^2 | -6.832094E-10 | -8.387474E-10 | 4.641481E-08 | 4.986137E-10 | -3.756201E-10 | 4.889670E-12 |
| x^0 y^4 | -3.650106E-10 | -1.792083E-09 | 1.421362E-08 | -2.276942E-11 | -1.570266E-10 | -6.742299E-13 |
| x^4 y^1 | -2.733767E-13 | 6.076221E-14 | 5.575586E-12 | 2.052887E-13 | 5.813450E-12 | 1.227022E-14 |
| x^2 y^3 | 2.569784E-13 | -3.305564E-12 | 2.501762E-11 | 1.813602E-12 | 4.127069E-12 | 1.854533E-14 |
| x^0 y^5 | 5.383536E-13 | -4.671158E-12 | 4.850910E-11 | 2.823530E-15 | 7.849310E-12 | 1.955096E-14 |
| x^6 y^0 | 4.513555E-16 | -4.083835E-17 | -3.635906E-15 | -4.536592E-17 | -5.543810E-14 | -4.513033E-18 |
| x^4 y^2 | 2.349138E-15 | 9.247813E-16 | -1.827375E-12 | 7.048822E-16 | -1.691791E-13 | -2.617095E-17 |
| x^2 y^4 | 1.221804E-15 | -1.475568E-14 | -2.874053E-12 | 2.536473E-15 | -1.609459E-13 | -2.147640E-17 |
| x^0 y^6 | -4.431890E-16 | -8.650187E-15 | -1.269525E-12 | -1.581578E-16 | -5.773591E-14 | -2.503895E-17 |
| x^6 y^1 | -1.847900E-18 | -1.387611E-18 | 9.189317E-17 | 3.882953E-19 | -1.080425E-16 | 3.493132E-20 |
| x^4 y^3 | -3.228227E-18 | 1.481462E-17 | -4.339139E-16 | 2.797715E-18 | 1.002818E-16 | 6.330571E-20 |
| x^2 y^5 | -2.907362E-18 | -4.256741E-17 | 1.197091E-14 | 1.581265E-18 | 1.613195E-16 | 8.851097E-20 |
| x^0 y^7 | 1.595425E-19 | -1.026239E-17 | 5.678497E-15 | -1.058183E-19 | -1.743311E-16 | 2.418894E-20 |
| x^8 y^0 | 3.017097E-21 | -2.333614E-21 | 1.206529E-26 | 3.322521E-22 | -1.413313E-19 | -2.071045E-23 |
| x^6 y^2 | 4.014897E-21 | -6.920033E-21 | 8.613745E-17 | 1.476710E-21 | -3.584722E-18 | -1.022439E-22 |
| x^4 y^4 | -6.487009E-22 | 1.004557E-19 | 2.309165E-16 | 4.795974E-21 | -7.147867E-18 | -9.366656E-23 |
| x^2 y^6 | 3.456776E-21 | -6.325600E-20 | 2.019543E-17 | -7.071914E-22 | -5.502952E-18 | -1.051734E-22 |
| x^0 y^8 | -5.301626E-23 | -1.378802E-21 | -1.904111E-17 | -1.256201E-22 | -1.575181E-18 | 4.756422E-25 |
| x^8 y^1 | -2.260764E-23 | 1.439582E-23 | -3.269686E-19 | 2.483217E-24 | -2.672001E-21 | 7.162181E-26 |
| x^6 y^3 | -1.568705E-24 | 4.062122E-23 | -7.597712E-19 | 3.207123E-24 | 5.172165E-21 | 2.612455E-25 |
| x^4 y^5 | 2.735891E-24 | 3.975271E-22 | -1.249713E-18 | 4.852746E-24 | -5.043052E-21 | 3.899712E-25 |
| x^2 y^7 | -2.312484E-24 | 3.601507E-24 | -2.133106E-19 | 3.147427E-25 | -1.379142E-21 | 1.354536E-25 |
| x^0 y^9 | -8.447456E-26 | 1.249090E-28 | 7.207007E-20 | 1.151406E-25 | 4.582584E-21 | -6.393761E-27 |
| x^10 y^0 | 2.121654E-26 | 5.115082E-26 | 1.829021E-21 | 8.096507E-28 | -7.989615E-23 | -3.267135E-29 |
| x^8 y^2 | 2.738199E-26 | 1.507565E-25 | -8.918687E-21 | 3.057789E-27 | -2.961419E-22 | -4.343045E-28 |
| x^6 y^4 | -4.763760E-27 | 2.286978E-25 | -4.489181E-21 | 3.115461E-28 | -6.671108E-22 | -1.029638E-27 |
| x^4 y^6 | 4.202255E-28 | 6.698867E-25 | -1.153880E-21 | -2.859639E-28 | -6.951467E-22 | -1.166672E-27 |
| x^2 y^8 | -6.862750E-29 | 9.868235E-26 | -2.120520E-22 | 4.286799E-28 | -2.841339E-22 | -5.074033E-28 |
| x^0 y^10 | 3.215292E-30 | -4.581670E-26 | -7.814640E-23 | -1.087730E-29 | -6.284965E-23 | -1.471291E-28 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -327.769 | 11.890 | 0 | 0 | decenter first |
| 3 | 0 | 327.769 | -11.890 | 0 | 0 | tilts first |
| 4 | 0 | 86.524 | 5.484 | 0 | 0 | decenter first |
| 6 | 0 | -86.524 | -5.484 | 0 | 0 | tilts first |
| 7 | 0 | -213.237 | 0.147 | 0 | 0 | decenter first |
| 9 | 0 | 213.237 | -0.147 | 0 | 0 | tilts first |
| 10 | 0 | 52.226 | 16.663 | 0 | 0 | decenter first |
| 12 | 0 | -52.226 | -16.663 | 0 | 0 | tilts first |
| 13 | 0 | -287.973 | -1.027 | 0 | 0 | decenter first |
| 15 | 0 | 287.973 | 1.027 | 0 | 0 | tilts first |
| 16 | 0 | -300.503 | -2.467 | 0 | 0 | decenter first |
| 18 | 0 | 300.503 | 2.467 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| off | object-image offset | distance in y between the middle of the field on the mask and on the wafer | 389 | mm | 1 | printed | text |
| len | distance between mask and wafer | along z | 1429 | mm | 1 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion and the coatings, where the patent gives them: see
  text.md.
- The entrance pupil, printed as 1000 mm in front of the object: a trace gives 1004 mm in x and 1009
  mm in y.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 5.1 um (rms) in the middle of the field, and within 5.2 um at its edges and corners. At the
  wafer that is 0.64 um and 0.65 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image offset comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- The text gives the length as "1.429 mm". The table adds up to 1429 mm, so the point separates the
  thousands.
