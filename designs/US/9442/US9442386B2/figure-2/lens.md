# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 8x, NA 0.5

- lens: US9442386B2/figure-2
- source: US9442386B2
- example: FIG. 2, tables 1 to 3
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
light. By Carl Zeiss SMT, from the patent "Imaging optics". The mirrors are XY polynomials up to
order 4, symmetric in x, and each is shifted and tilted. The last mirror has a hole for the light,
so the middle of the light cone is blocked.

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
  common axis. The patent prints the turn with the other sign: its "X-rotation" -12.787 of mirror 1
  is a tilt about x of +12.787 here, and so on.

## System

- Object at a distance of 263.973 from surface 1.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 104.62), (52, 104.62), (0, 100.62), (0, 108.62).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 6 deg.
- Stop: surface 8, mirror 3. The text calls it the pupil mirror and says that the stop can sit
  there. Its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 294.632 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -163.973 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 677.341 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1121.158 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 318.925 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -848.002 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 396.851 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 1586.844 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | 1610.696 | 0 | mirror | mirror 5 |
| 15 | coordinate break |  | -697.387 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | 951.407 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 737.387 |  |  |
| 19 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 17 |
|---|---|---|---|---|---|---|
| K | -1.107380E+00 | -6.922178E-01 | 4.604190E-01 | -9.070490E-01 | 1.921763E+01 | 3.351539E-01 |
| x^2 y^0 | -1.128522E-03 | -1.453589E-04 | -6.996584E-04 | -7.777355E-04 | -1.436342E-04 | 3.354789E-05 |
| x^0 y^2 | -1.159973E-03 | -1.432548E-04 | -6.658993E-04 | -7.779247E-04 | -1.460604E-04 | 3.345270E-05 |
| x^2 y^1 | -8.685192E-08 | 9.438147E-09 | 2.709788E-07 | 4.768829E-10 | 1.219803E-09 | 7.494169E-10 |
| x^0 y^3 | -5.480818E-08 | 1.821581E-08 | 3.081899E-07 | 4.735357E-10 | 2.179734E-09 | 7.185939E-10 |
| x^4 y^0 | 0 | 0 | -3.510369E-09 | -6.986158E-11 | 4.809903E-10 | 9.888892E-13 |
| x^2 y^2 | 0 | 0 | -7.066022E-09 | -1.393082E-10 | 9.641836E-10 | 1.778472E-12 |
| x^0 y^4 | 0 | 0 | -3.551286E-09 | -6.941280E-11 | 4.830886E-10 | 7.836027E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 131.752 | 12.787 | 0 | 0 | decenter first |
| 3 | 0 | -131.752 | -12.787 | 0 | 0 | tilts first |
| 4 | 0 | 232.510 | 21.267 | 0 | 0 | decenter first |
| 6 | 0 | -232.510 | -21.267 | 0 | 0 | tilts first |
| 7 | 0 | 15.389 | 1.854 | 0 | 0 | decenter first |
| 9 | 0 | -15.389 | -1.854 | 0 | 0 | tilts first |
| 10 | 0 | -92.550 | -3.418 | 0 | 0 | decenter first |
| 12 | 0 | 92.550 | 3.418 | 0 | 0 | tilts first |
| 13 | 0 | -104.036 | 0.205 | 0 | 0 | decenter first |
| 15 | 0 | 104.036 | -0.205 | 0 | 0 | tilts first |
| 16 | 0 | -104.318 | -0.032 | 0 | 0 | decenter first |
| 18 | 0 | 104.318 | 0.032 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.125 |  | 0.002 | printed | text, 8x smaller at the wafer |
| na | numerical aperture at the wafer |  | 0.5 |  | 0.004 | printed | text |
| off | object-image offset | distance in y between the middle of the field on the mask and on the wafer | 208 | mm | 1 | printed | text |
| len | distance between mask and wafer | along z | 2000 | mm | 1 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion and the coatings, where the patent gives them: see
  text.md.
- The entrance pupil, printed as "1000 m" in front of the object. A trace gives about 250 m in x and
  18 m in y, so the middle rays of all points are nearly parallel at the mask and meters are meant.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 3.9 um (rms) in the middle of the field, and within 4 um at its edges and corners. At the
  wafer that is 0.49 um and 0.5 um. The magnification comes out as 1/8.000 in x and 1/8.000 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image offset comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- In the table of the radii the last row is called "Object plane" a second time. It is the image
  plane.
