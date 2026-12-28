# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.45, first biconic design

- lens: US10139734B2/figure-4
- source: US10139734B2
- example: FIG. 4, tables 1 to 3 for FIG. 4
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
  common axis. The patent also shifts the mirrors by less than 0.4 mm along z. These shifts are part
  of the thicknesses here.

## System

- Object at a distance of 651.679985 from surface 1. The object of this table is the wafer.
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
| 2 | biconic with XY polynomial | y: -695.461389, x: -730.418621 | 0 | mirror | mirror 6, half diameter 314.4 |
| 3 | coordinate break |  | -581.627358 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: -450.015516, x: -718.136699 | 0 | mirror | mirror 5, half diameter 70.9 |
| 6 | coordinate break |  | 1674.146754 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: -1519.950809, x: -1479.858765 | 0 | mirror | mirror 4, half diameter 241.0 |
| 9 | coordinate break |  | -782.533725 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: -2348.88962, x: -3054.558447 | 0 | mirror | mirror 3, half diameter 124.9 |
| 12 | coordinate break |  | 616.439661 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: 1820.838079, x: 6693.502278 | 0 | mirror | mirror 2, half diameter 97.6 |
| 15 | coordinate break |  | -637.418588 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: 1493.96274, x: 1587.769621 | 0 | mirror | mirror 1, half diameter 177.1 |
| 18 | coordinate break |  | 1259.306081 |  |  |
| 19 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^1 | 2.593432E-08 | 1.008276E-06 | -1.548556E-08 | -4.495074E-07 | -3.447547E-07 | 4.728772E-08 |
| x^0 y^3 | 1.816294E-09 | 6.271797E-07 | -1.605825E-08 | -3.699090E-07 | -7.367532E-07 | 1.006855E-08 |
| x^4 y^0 | -2.581285E-11 | -2.088084E-09 | 3.051999E-13 | 1.974959E-11 | 3.300184E-10 | -3.316485E-11 |
| x^2 y^2 | -3.739584E-11 | -5.201332E-09 | -4.932920E-12 | -1.943139E-10 | 4.007489E-10 | -9.057381E-11 |
| x^0 y^4 | -1.960091E-11 | -2.927261E-09 | -6.382094E-12 | -3.413835E-10 | 3.824618E-10 | -4.825477E-11 |
| x^4 y^1 | 3.946994E-14 | 1.245128E-11 | -8.869556E-15 | 5.859032E-14 | -2.835232E-12 | 8.835702E-14 |
| x^2 y^3 | 5.305196E-14 | 2.996210E-11 | -1.699064E-14 | -2.778702E-13 | -3.060645E-12 | 1.653309E-13 |
| x^0 y^5 | 1.033745E-14 | 5.872764E-12 | -5.576501E-15 | -3.243764E-14 | 2.022385E-12 | -1.378486E-15 |
| x^6 y^0 | -5.740145E-17 | -1.776250E-14 | 2.677881E-18 | 1.664031E-16 | -4.528791E-18 | -8.226743E-18 |
| x^4 y^2 | -1.315074E-16 | -8.338090E-14 | 3.142609E-19 | 3.636635E-16 | -1.014589E-14 | -8.961030E-17 |
| x^2 y^4 | -1.208373E-16 | -1.615823E-13 | -7.895712E-18 | -2.946884E-16 | -1.454096E-14 | 4.458098E-17 |
| x^0 y^6 | -5.239537E-17 | -1.092589E-13 | 1.209416E-18 | 1.458919E-15 | 6.187139E-15 | -2.229742E-17 |
| x^6 y^1 | 7.298464E-20 | 1.211236E-16 | -2.299786E-20 | -1.479750E-18 | -1.529157E-17 | -9.138596E-21 |
| x^4 y^3 | 1.686107E-19 | 2.849842E-16 | -8.405251E-21 | -3.591992E-18 | -5.266418E-17 | -1.020499E-19 |
| x^2 y^5 | 1.145584E-19 | 3.389464E-16 | -1.467503E-20 | -5.688439E-19 | -3.004811E-17 | 3.191275E-19 |
| x^0 y^7 | 3.578741E-20 | 7.817373E-16 | -2.703341E-20 | 3.109706E-18 | 4.993689E-17 | 4.566063E-19 |
| x^8 y^0 | -1.216545E-22 | -1.254392E-19 | -1.102430E-22 | -5.265228E-21 | 2.711739E-20 | -3.611131E-23 |
| x^6 y^2 | -4.039885E-22 | -8.796088E-19 | -2.365924E-23 | -2.130773E-20 | -4.745563E-21 | -5.250403E-22 |
| x^4 y^4 | -5.567174E-22 | -1.745516E-18 | 8.417054E-23 | -3.925462E-20 | -8.037418E-22 | -1.475751E-21 |
| x^2 y^6 | -3.573148E-22 | 2.260217E-18 | 7.241290E-24 | 2.922481E-20 | -5.586243E-21 | -3.974092E-21 |
| x^0 y^8 | -4.504401E-23 | 9.625317E-18 | 1.611640E-22 | 8.946604E-20 | -7.108347E-19 | -2.529474E-21 |
| x^8 y^1 | 6.991530E-26 | 3.525878E-21 | 7.154979E-25 | 1.193443E-22 | -1.219907E-21 | 1.248910E-24 |
| x^6 y^3 | 3.156832E-25 | 1.192241E-20 | -5.107575E-25 | 6.025043E-23 | -2.766813E-21 | -1.568785E-25 |
| x^4 y^5 | 5.024594E-25 | 1.971608E-20 | -1.147631E-24 | -2.665479E-22 | 1.160152E-22 | -1.530696E-24 |
| x^2 y^7 | 4.665603E-25 | 4.593422E-20 | -4.483211E-25 | 2.001142E-22 | 5.372439E-21 | -3.151943E-24 |
| x^0 y^9 | 9.623672E-26 | -1.793203E-20 | 2.150979E-24 | 1.237155E-21 | 2.122948E-21 | 4.190563E-25 |
| x^10 y^0 | -1.090326E-28 | -6.511812E-24 | 3.985185E-27 | 5.490790E-25 | -3.492145E-24 | 7.169228E-28 |
| x^8 y^2 | -4.430812E-28 | -6.532166E-23 | 2.799477E-27 | 1.584518E-24 | -2.441906E-23 | 1.094222E-26 |
| x^6 y^4 | -1.039695E-27 | -1.125062E-22 | -5.483577E-27 | 1.152915E-24 | -3.026542E-23 | 3.806355E-27 |
| x^4 y^6 | -1.252913E-27 | -2.754617E-23 | -3.184822E-27 | 2.118193E-24 | 1.866549E-23 | 2.650401E-27 |
| x^2 y^8 | -1.006737E-27 | -9.272916E-22 | 1.393890E-27 | 3.786350E-24 | 6.525206E-23 | 9.738379E-26 |
| x^0 y^10 | -4.772904E-28 | -1.736900E-21 | 5.835930E-27 | 3.083628E-24 | 4.441742E-23 | 6.751120E-26 |
| x^10 y^1 | 4.688451E-31 | -4.414724E-27 | -1.068678E-29 | -5.395849E-27 | 1.145695E-26 | -1.389074E-29 |
| x^8 y^3 | 1.723152E-30 | -1.115632E-25 | -5.240566E-31 | -1.202610E-26 | 7.367449E-27 | -1.970209E-29 |
| x^6 y^5 | 3.104945E-30 | 9.246722E-25 | 1.887331E-29 | 5.739726E-27 | -3.841853E-26 | 8.525725E-29 |
| x^4 y^7 | 3.348997E-30 | 9.853986E-25 | 3.099160E-29 | 5.630609E-26 | 1.328451E-25 | 2.209172E-29 |
| x^2 y^9 | 7.843296E-31 | -3.250376E-24 | 2.377965E-29 | 4.388342E-26 | -1.006728E-25 | 3.004455E-29 |
| x^0 y^11 | -2.913680E-33 | -1.718841E-24 | 4.341313E-30 | -2.149758E-26 | -1.149469E-25 | -1.049831E-28 |
| x^12 y^0 | -1.106988E-33 | 2.306411E-28 | -5.000261E-32 | -2.298423E-29 | 1.497569E-28 | -1.314752E-32 |
| x^10 y^2 | -5.075849E-33 | 1.055697E-27 | -6.567258E-32 | -8.524359E-29 | 5.013504E-28 | -7.410884E-32 |
| x^8 y^4 | -1.136769E-32 | 2.669839E-27 | 4.759082E-32 | -1.083205E-28 | 9.590962E-28 | -3.194105E-32 |
| x^6 y^6 | -1.515660E-32 | -2.553922E-26 | 1.151403E-31 | 3.898206E-29 | 2.389718E-28 | 9.912400E-31 |
| x^4 y^8 | -1.412396E-32 | -5.392641E-26 | 9.606589E-32 | 2.552871E-28 | 2.056472E-28 | 4.875411E-31 |
| x^2 y^10 | -5.093779E-33 | -1.467350E-26 | 4.861046E-32 | 1.335646E-28 | -2.310159E-27 | -5.254120E-31 |
| x^0 y^12 | 8.540529E-35 | 1.148198E-25 | 3.549233E-33 | -8.236864E-29 | -1.101174E-27 | -9.384409E-31 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0.023609 | 5.094249 | 0 | 0 | decenter first |
| 3 | 0 | -0.023609 | -5.094249 | 0 | 0 | tilts first |
| 4 | 0 | 104.64638 | 5.278718 | 0 | 0 | decenter first |
| 6 | 0 | -104.64638 | -5.278718 | 0 | 0 | tilts first |
| 7 | 0 | 93.256202 | 11.491578 | 0 | 0 | decenter first |
| 9 | 0 | -93.256202 | -11.491578 | 0 | 0 | tilts first |
| 10 | 0 | 418.860993 | 9.918672 | 0 | 0 | decenter first |
| 12 | 0 | -418.860993 | -9.918672 | 0 | 0 | tilts first |
| 13 | 0 | 448.13847 | 8.967549 | 0 | 0 | decenter first |
| 15 | 0 | -448.13847 | -8.967549 | 0 | 0 | tilts first |
| 16 | 0 | 689.823399 | 5.910404 | 0 | 0 | decenter first |
| 18 | 0 | -689.823399 | -5.910404 | 0 | 0 | tilts first |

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
  within 0.059 um (rms) in the middle of the field and within 0.078 um at its edges and corners. At
  the wafer that is 0.015 um and 0.02 um. The magnification comes out as 1/4.000 in x and 1/4.000 in
  y, the middle ray meets the mask 887.121 mm beside the middle of the field on the wafer.
- The patent prints the turns with the other sign: with the printed sign there is no picture, with
  the other sign it is sharp.
- The table does not say where the mask lies in y. It was found by tracing.
