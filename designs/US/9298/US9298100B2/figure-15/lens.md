# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.7

- lens: US9298100B2/figure-15
- source: US9298100B2
- example: FIG. 15, tables 11 and 12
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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -6.675 of mirror 1
  is a tilt about x of +6.675 here, and so on.

## System

- Object at a distance of 413.264 from surface 1.
- Numerical aperture at the object 0.0875.
- Fields, object height in mm as (x, y): (0, 104.03), (52, 104.03), (0, 100.03), (0, 108.03).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 5.9 deg.
- Stop: the patent puts it at mirror 3, surface 8. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 289.172 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -313.264 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 680.603 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 689.549 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 333.217 | 0 | mirror | mirror 3, stop here |
| 9 | coordinate break |  | -255.285 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 400.498 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 908.331 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 1757.579 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -620.526 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 834.338 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 660.526 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -1.030576E+00 | -2.635304E-01 | 4.190202E+00 | -2.532242E-01 | 3.343958E+01 | 2.989093E-01 |
| x^2 y^0 | -6.535480E-04 | -9.651094E-05 | -6.315149E-04 | -1.860891E-04 | 6.210957E-06 | 3.467308E-05 |
| x^0 y^2 | -6.703313E-04 | -1.285085E-04 | -5.894828E-04 | -1.055800E-04 | 3.848982E-07 | 3.293719E-05 |
| x^2 y^1 | -1.109153E-07 | 9.418989E-09 | 5.191842E-07 | -1.736028E-07 | -3.604297E-08 | -1.901465E-09 |
| x^0 y^3 | -1.849968E-07 | 1.804370E-08 | 1.052875E-08 | -3.008104E-07 | -1.255871E-08 | -7.306681E-10 |
| x^4 y^0 | -3.455652E-10 | -6.435672E-11 | -1.959503E-08 | -1.181975E-10 | 9.251123E-10 | 9.219996E-13 |
| x^2 y^2 | 8.907151E-11 | -1.169230E-10 | -2.854507E-08 | 3.223161E-11 | 1.828013E-09 | 3.292930E-12 |
| x^0 y^4 | -6.694084E-09 | -1.746102E-11 | -1.100719E-08 | 5.508116E-10 | 9.590508E-10 | 2.723624E-12 |
| x^4 y^1 | -6.682583E-13 | 6.169836E-15 | -4.579394E-11 | -4.554803E-13 | -1.075058E-13 | -9.398044E-17 |
| x^2 y^3 | -3.764773E-12 | 1.837427E-13 | 8.072483E-13 | -1.108837E-12 | 1.733346E-14 | -1.372960E-15 |
| x^0 y^5 | 3.946729E-11 | 1.501209E-15 | 4.522011E-11 | -1.761285E-12 | 5.059303E-14 | -1.418313E-15 |
| x^6 y^0 | -2.950759E-14 | 5.555342E-16 | -4.772179E-13 | 2.049340E-16 | 1.249728E-15 | 6.302080E-19 |
| x^4 y^2 | -3.981976E-14 | 7.309283E-17 | -1.369581E-12 | 2.599849E-15 | 4.180701E-15 | 1.406199E-18 |
| x^2 y^4 | 6.662007E-14 | -1.567936E-16 | -1.344358E-12 | -6.991042E-15 | 4.324958E-15 | 9.589967E-19 |
| x^0 y^6 | -6.296271E-14 | 5.254697E-18 | -3.274586E-13 | -1.365187E-15 | 1.317067E-15 | 4.531531E-19 |
| x^6 y^1 | 9.572567E-16 | -4.550481E-18 | -2.349696E-17 | -2.327425E-17 | 1.147404E-18 | -5.815673E-22 |
| x^4 y^3 | 1.729544E-15 | -5.168321E-21 | -6.343836E-16 | -6.844084E-17 | 1.396280E-18 | -1.101533E-21 |
| x^2 y^5 | 2.003151E-16 | -1.086056E-20 | 7.211912E-17 | 3.651614E-17 | 2.129037E-19 | -6.825077E-22 |
| x^0 y^7 | -6.259873E-17 | 0 | 1.314567E-15 | 4.966906E-18 | 4.944608E-20 | -3.674224E-22 |
| x^8 y^0 | 8.514832E-19 | 5.499001E-21 | -1.315946E-17 | 1.431441E-20 | 5.935619E-21 | 2.351396E-25 |
| x^6 y^2 | -1.930952E-17 | 1.021410E-20 | -3.809772E-17 | 2.893679E-19 | 2.146809E-20 | 1.941034E-24 |
| x^4 y^4 | -2.629657E-17 | -5.261250E-22 | -4.023107E-17 | 4.708584E-19 | 2.844557E-20 | 3.285122E-24 |
| x^2 y^6 | -7.113538E-18 | -2.063344E-22 | -3.710671E-17 | -1.202904E-19 | 1.718587E-20 | 6.947595E-25 |
| x^0 y^8 | -6.688170E-19 | -9.807129E-23 | -1.246348E-17 | -1.007426E-20 | 5.947625E-21 | 5.352899E-25 |
| x^8 y^1 | -2.167642E-20 | -1.475245E-23 | -4.375451E-20 | -3.593805E-22 | -6.272355E-24 | -6.386618E-29 |
| x^6 y^3 | 1.577014E-19 | -7.541034E-24 | 1.407216E-21 | -1.733010E-21 | -1.503182E-23 | -2.378905E-27 |
| x^4 y^5 | 1.475476E-19 | 2.828164E-25 | 2.164416E-19 | -1.819583E-21 | -5.558949E-24 | -4.818316E-27 |
| x^2 y^7 | 2.386767E-20 | 2.916090E-26 | 4.037031E-19 | 1.506408E-22 | 1.500592E-23 | -2.782420E-27 |
| x^0 y^9 | 2.686189E-21 | -3.808616E-26 | 1.365101E-19 | 2.759985E-23 | 9.373049E-24 | 3.697377E-29 |
| x^10 y^0 | 6.880195E-23 | 4.028878E-27 | -3.684363E-22 | 3.684053E-25 | 8.977447E-27 | 1.376079E-31 |
| x^8 y^2 | 1.028653E-22 | 7.179210E-27 | -5.946953E-21 | 1.412893E-24 | 6.817863E-26 | -3.343096E-30 |
| x^6 y^4 | -4.423830E-22 | -2.428875E-28 | -1.431825E-20 | 3.370257E-24 | 1.794556E-25 | -8.790772E-30 |
| x^4 y^6 | -2.798064E-22 | 1.268239E-28 | -9.083451E-21 | 2.674694E-24 | 2.401259E-25 | -2.285964E-30 |
| x^2 y^8 | -1.113049E-23 | -1.289425E-30 | 4.131039E-22 | -1.824536E-27 | 1.599496E-25 | 5.901778E-30 |
| x^0 y^10 | 1.536113E-24 | 0 | 9.866128E-22 | 9.363641E-28 | 1.894848E-26 | 1.501949E-30 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 76.368 | 6.675 | 0 | 0 | decenter first |
| 3 | 0 | -76.368 | -6.675 | 0 | 0 | tilts first |
| 4 | 0 | -281.911 | -24.349 | 0 | 0 | decenter first |
| 6 | 0 | 281.911 | 24.349 | 0 | 0 | tilts first |
| 7 | 0 | 194.003 | -2.204 | 0 | 0 | decenter first |
| 9 | 0 | -194.003 | 2.204 | 0 | 0 | tilts first |
| 10 | 0 | -24.759 | -25.034 | 0 | 0 | decenter first |
| 12 | 0 | 24.759 | 25.034 | 0 | 0 | tilts first |
| 13 | 0 | 94.122 | 0.109 | 0 | 0 | decenter first |
| 15 | 0 | -94.122 | -0.109 | 0 | 0 | tilts first |
| 16 | 0 | 96.437 | 0.453 | 0 | 0 | decenter first |
| 18 | 0 | -96.437 | -0.453 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.7 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middle of the field on the mask and on the wafer | 13.86 | mm | 0.5 | printed | text |
| len | distance between mask and wafer | along z | 1483 | mm | 1 | printed | text |
| cra | angle of the middle ray at the mask | to the normal | 5.9 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 6.7 um (rms) in the middle of the field, and within 6.8 um at its edges and corners. At the
  wafer that is 0.84 um and 0.86 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- A ray can meet the formula of mirror 2 more than once. A program that starts its search far from
  the mirror may take the wrong crossing for the rays at the edge. The right one lies within 700 mm
  of the vertex, where the root of the conic exists.
