# Microscope objective with 4 freeform mirrors for ultraviolet light, 10x, NA 0.8

- lens: US9298100B2/figure-16
- source: US9298100B2
- example: FIG. 16, tables 13 and 14
- type: microscope objective, mirrors
- elements: 4
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.8
- magnification: 0.1
- wavelength_um: 0.193
- reading: AI

## Description

A microscope objective with four freeform mirrors for inspecting wafers with ultraviolet light of
193 nm. It magnifies 10 times with a numerical aperture of 0.8. By Carl Zeiss SMT, from the patent
"Imaging optical system". The mirrors are XY polynomials up to order 6, symmetric in x, and each is
shifted and tilted. The last mirror has a hole for the light, so the middle of the light cone is
blocked. The table goes from the magnified picture to the wafer.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -2.721 of mirror 1
  is a tilt about x of +2.721 here, and so on.

## System

- Object at a distance of 1350.229 from surface 1.
- Numerical aperture at the object 0.08.
- Fields, object height in mm as (x, y): (0, 0.24), (4, 0.24), (0, -3.76), (0, 4.24).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -13.96 deg.
- Stop: not given.
- Wavelengths: 0.193 um. The main one is 0.193 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 240.546 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -1110.493 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 435.560 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1653.485 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 756.829 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -422.992 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 530.970 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 462.991 |  |  |
| 13 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 |
|---|---|---|---|---|
| K | -1.387402E+00 | -9.186277E-01 | 2.479623E+01 | 1.846234E-01 |
| x^2 y^0 | -1.972513E-03 | -8.152652E-04 | 4.304599E-04 | 3.443510E-05 |
| x^0 y^2 | -2.046135E-03 | -8.219532E-04 | 4.280214E-04 | 3.442623E-05 |
| x^2 y^1 | 4.924422E-07 | 1.043274E-08 | 1.420911E-07 | -1.467857E-09 |
| x^0 y^3 | 3.892760E-07 | 1.233789E-08 | 1.433179E-07 | -1.285787E-09 |
| x^4 y^0 | 2.843271E-09 | -8.849537E-11 | 5.644150E-09 | 5.790124E-12 |
| x^2 y^2 | 6.307229E-09 | -1.868473E-10 | 1.095525E-08 | 1.192799E-11 |
| x^0 y^4 | 3.357640E-09 | -9.886660E-11 | 5.323173E-09 | 6.015673E-12 |
| x^4 y^1 | 3.303637E-13 | 1.821786E-14 | -9.065558E-13 | 2.636707E-15 |
| x^2 y^3 | 4.517153E-13 | 3.654773E-14 | -1.999032E-12 | 4.573973E-15 |
| x^0 y^5 | -1.472281E-14 | 1.913697E-14 | -1.039223E-12 | 1.907361E-15 |
| x^6 y^0 | -1.567647E-14 | -2.778349E-17 | 3.227077E-14 | 6.941174E-18 |
| x^4 y^2 | -4.271994E-14 | -8.658416E-17 | 9.037002E-14 | 1.569376E-17 |
| x^2 y^4 | -3.766656E-14 | -8.931045E-17 | 8.435334E-14 | 1.111043E-17 |
| x^0 y^6 | -1.062731E-14 | -3.096033E-17 | 2.620546E-14 | 2.369368E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -419.012 | 2.721 | 0 | 0 | decenter first |
| 3 | 0 | 419.012 | -2.721 | 0 | 0 | tilts first |
| 4 | 0 | -607.162 | -8.467 | 0 | 0 | decenter first |
| 6 | 0 | 607.162 | 8.467 | 0 | 0 | tilts first |
| 7 | 0 | -478.467 | -0.209 | 0 | 0 | decenter first |
| 9 | 0 | 478.467 | 0.209 | 0 | 0 | tilts first |
| 10 | 0 | -476.646 | 0.024 | 0 | 0 | decenter first |
| 12 | 0 | 476.646 | -0.024 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | from the magnified picture to the wafer | 0.1 |  | 0.002 | printed | text, magnifies 10 times |
| na | numerical aperture at the wafer |  | 0.8 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middles of the two fields | 477 | mm | 1.43 | printed | text |
| len | distance between object and image | along z | 1933 | mm | 1 | printed | text |
| cra | angle of the middle ray at the image of the microscope | to the normal | 13.8 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the
  magnified picture within 6.5 um (rms) in the middle of the field, and within 6.8 um at its edges
  and corners. At the wafer that is 0.65 um and 0.68 um. The magnification comes out as 1/10.000 in
  x and 1/10.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
