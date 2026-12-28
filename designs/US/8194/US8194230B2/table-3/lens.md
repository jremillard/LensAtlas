# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, NA 0.4, first design

- lens: US8194230B2/table-3
- source: US8194230B2
- example: table 3 and 3A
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
including the same". The mirrors are XY polynomials up to order 9, symmetric in x, and each is
shifted and tilted. The picture is sharp to a tenth of a micrometer, which tests all coefficients.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -10.857 is a tilt
  about x of +10.857 here, and so on.

## System

- Object at a distance of 719.154 from surface 1.
- Numerical aperture at the object 0.1.
- Fields, object height in mm as (x, y): (0, 110). The patent does not print where the field lies:
  see Notes.
- The middle of the light cone at the object is tilted: its slope angle in y is about -6.9 deg.
- Stop: not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | -1768.086 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -427.871 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 2334.525 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 575.634 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 352.553 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -347.888 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 610.853 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 933.638 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 431.588 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -434.965 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 521.464 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 479.940 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -7.735395E+00 | -6.005799E+01 | -3.751432E-01 | -8.758413E-01 | 6.604547E+00 | 8.612526E-02 |
| x^0 y^1 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^2 y^0 | -1.485069E-04 | -1.263679E-04 | -2.624294E-04 | 1.347923E-05 | -1.388138E-04 | -6.931036E-06 |
| x^0 y^2 | -1.726040E-04 | -1.711814E-04 | -1.005287E-03 | -3.665045E-05 | 1.295215E-04 | 8.615161E-06 |
| x^2 y^1 | -5.200823E-08 | -4.156617E-07 | 7.669496E-07 | -5.478449E-08 | 9.580682E-07 | -4.043887E-09 |
| x^0 y^3 | -3.734392E-08 | -4.637041E-08 | -5.212076E-07 | 4.563436E-08 | 1.158899E-07 | -6.370253E-09 |
| x^4 y^0 | -1.602036E-10 | 1.080674E-09 | -1.784900E-08 | 3.290440E-10 | 2.227159E-09 | -4.223672E-11 |
| x^2 y^2 | -5.655636E-10 | 1.150736E-09 | 9.356049E-09 | -1.772824E-10 | 7.086270E-09 | -3.649540E-11 |
| x^0 y^4 | 7.840007E-11 | 1.816509E-09 | 1.947612E-09 | 9.043201E-10 | 3.962050E-09 | 5.321857E-12 |
| x^4 y^1 | -9.204024E-14 | 2.366905E-12 | -2.677935E-11 | -8.314955E-13 | -1.528996E-11 | 2.788263E-15 |
| x^2 y^3 | 1.079182E-12 | 3.100338E-12 | 3.708016E-11 | -5.930044E-12 | -2.181691E-11 | -3.366047E-14 |
| x^0 y^5 | -4.579479E-13 | -6.879640E-12 | -4.466462E-13 | 9.529833E-13 | -2.295402E-11 | -2.906642E-14 |
| x^6 y^0 | 6.241273E-17 | -3.829664E-15 | 1.521283E-13 | 1.097127E-15 | -3.501249E-14 | -6.862154E-17 |
| x^4 y^2 | 1.666766E-15 | 1.243647E-14 | 5.320614E-14 | 7.533431E-16 | 8.652054E-14 | -1.407857E-16 |
| x^2 y^4 | -2.345440E-15 | 2.162639E-15 | -5.453363E-14 | -1.396841E-14 | 4.036247E-13 | 1.131588E-17 |
| x^0 y^6 | -3.012261E-15 | -1.224080E-14 | -1.034267E-14 | 9.519542E-16 | 1.105527E-13 | 3.923271E-17 |
| x^6 y^1 | 3.484859E-18 | -9.656525E-18 | -6.882044E-16 | 7.124323E-18 | 8.790794E-16 | 2.032080E-20 |
| x^4 y^3 | -2.997302E-18 | -1.020453E-16 | -4.147278E-16 | 1.059357E-17 | 9.581262E-16 | -8.784820E-20 |
| x^2 y^5 | 3.436846E-18 | 2.303857E-17 | -1.104525E-16 | -1.635704E-17 | -1.619074E-15 | -2.001426E-19 |
| x^0 y^7 | 1.247042E-17 | 1.643841E-16 | 4.675424E-17 | -7.809506E-19 | -3.824576E-15 | -5.405817E-20 |
| x^8 y^0 | 6.566049E-22 | 4.616940E-20 | -8.583253E-18 | 1.135128E-21 | -4.651481E-19 | -3.090479E-22 |
| x^6 y^2 | -1.894284E-20 | -2.084017E-19 | -4.140672E-18 | 3.271179E-20 | -2.096068E-17 | -7.650033E-22 |
| x^4 y^4 | -4.216883E-21 | -3.239553E-19 | -3.670866E-18 | 4.460462E-20 | -8.776559E-17 | -1.201625E-22 |
| x^2 y^6 | -2.826171E-21 | -3.920562E-19 | 3.151001E-20 | 7.969094E-21 | -5.615799E-17 | 3.016401E-22 |
| x^0 y^8 | -1.315593E-20 | -3.058425E-19 | 2.416437E-20 | 8.284460E-22 | -1.006196E-17 | 1.721317E-22 |
| x^8 y^1 | -9.935149E-25 | -5.168771E-24 | -2.316832E-20 | -2.523681E-24 | 1.540486E-20 | -3.155606E-26 |
| x^6 y^3 | 3.001708E-23 | 1.226818E-21 | -2.812819E-21 | 3.078069E-23 | -1.510545E-19 | -4.150182E-25 |
| x^4 y^5 | 7.941504E-24 | 1.371322E-21 | -5.440197E-21 | 3.362723E-23 | -6.912241E-19 | -2.930215E-25 |
| x^2 y^7 | -9.194045E-25 | 7.101398E-22 | 4.152263E-22 | 1.093452E-23 | -4.418575E-19 | 3.377883E-25 |
| x^0 y^9 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^10 y^0 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^8 y^2 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^6 y^4 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^4 y^6 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^2 y^8 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |
| x^0 y^10 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 | 0.000000E+00 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -182.329 | 10.857 | 0 | 0 | decenter first |
| 3 | 0 | 182.329 | -10.857 | 0 | 0 | tilts first |
| 4 | 0 | -165.907 | 0.974 | 0 | 0 | decenter first |
| 6 | 0 | 165.907 | -0.974 | 0 | 0 | tilts first |
| 7 | 0 | 121.386 | 13.061 | 0 | 0 | decenter first |
| 9 | 0 | -121.386 | -13.061 | 0 | 0 | tilts first |
| 10 | 0 | 20.437 | 5.217 | 0 | 0 | decenter first |
| 12 | 0 | -20.437 | -5.217 | 0 | 0 | tilts first |
| 13 | 0 | 21.141 | 2.314 | 0 | 0 | decenter first |
| 15 | 0 | -21.141 | -2.314 | 0 | 0 | tilts first |
| 16 | 0 | 28.282 | 0.850 | 0 | 0 | decenter first |
| 18 | 0 | -28.282 | -0.850 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.005 | printed | text, demagnification 4x |
| na | numerical aperture at the image |  | 0.4 |  | 0.004 | printed | text |
| path | length of the light path, object to image | middle of the field | 3931 | mm | 2 | printed | text, optical path length |

## Printed but not compared

- The error of the wavefront, the distortion, angles of incidence, coatings and the deviation from
  the best-fit spheres: see the PDF and text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. At the object height y = 110 mm all rays of the full cone meet within 0.14 um (rms), at y
  = 71.687 mm. The path is 3931.0 mm long, NA at the image is 0.400, and the magnification 0.250.
- The sign of the turn and the place of the field were found by tracing. With the printed sign of
  the turn there is no picture.
