# Camera lens with two freeform prisms, 5 mm

- lens: US7515194B2/embodiment-1
- source: US7515194B2
- example: First embodiment, numerical data 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.98
- f_number: 2.5
- half_field_deg: 30.79
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus from the patent "Image pickup optical system". One prism in front of
the stop and one behind it fold the light. All their faces are free curved faces without an axis of
rotation. The cone of light is wider in x than in y: the F-number is 2.5 in x and 3.34 in y.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, measured from surface 1.
  The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C2 (x), C3 (y), C4 (x²), C5 (xy), C6 (y²),
  C7 (x³), C8 (x²y), C10 (y³), C11 (x⁴) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 10, a circle of 1.54 diameter.
- Entrance pupil diameter 1.99. This is in x. In y it is 1.48. Rays are aimed at the stop, which
  cuts the light to this ellipse.
- Fields, field angle in deg as (x, y): (0, 0), (25.5, 0), (0, 19.65), (0, -19.65), (25.5, 19.65),
  (25.5, -19.65).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane, 4.48 wide in x and 3.36 in y.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.4950 / 65 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 0.25 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 3.8484862 | 1.6069 / 27 | entrance of the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -2.7777167 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.9551995 | air | exit of the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.1921875 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 5.3548557 | 1.5091 / 56.2 | entrance of the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 3.1784 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 3.8588281 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0.2998 | air | exit of the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.5 | 1.5163 / 64.1 | cover glass, surface 11 in the patent |
| 21 | sphere | infinity | 0.59 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0 | 0 | -0.047769 | 0.0027031 | 0 | 0 | 0 |
| x^2 y^0 | 0.03468 | -0.0025129 | 0.054512 | -0.086219 | 0.028775 | 0.021021 | -0.05565 |
| x^0 y^2 | 0.051485 | 0.015256 | 0.038915 | 0.062598 | 0.024982 | 0.0048223 | -0.069338 |
| x^2 y^1 | -0.0014081 | -0.001008 | -0.0029262 | 0.0078028 | 0.001421 | 4.556500E-04 | 0.0081177 |
| x^0 y^3 | -5.147200E-04 | 0.0010732 | 0.006145 | 6.672200E-04 | -1.961500E-04 | -5.993800E-04 | -0.0010109 |
| x^4 y^0 | 1.807800E-04 | 2.966600E-05 | 5.090400E-04 | -2.609600E-04 | -2.201500E-05 | 2.633300E-05 | 0.0010414 |
| x^2 y^2 | 3.446300E-04 | -3.261400E-04 | 0.011362 | 0.0062936 | 3.002700E-04 | -4.197600E-04 | 0.0044437 |
| x^0 y^4 | -2.018500E-04 | -6.543000E-05 | 6.467300E-04 | -3.984800E-04 | 7.210200E-05 | -1.280100E-04 | 0.0019271 |
| x^4 y^1 | 1.299200E-05 | 2.195500E-05 | 4.455000E-04 | 8.910500E-05 | -4.403900E-06 | 2.462500E-06 | -1.202200E-04 |
| x^2 y^3 | 1.725700E-05 | -3.904400E-05 | -0.0012918 | -8.563800E-04 | 1.002400E-06 | 3.129700E-05 | 4.761600E-04 |
| x^0 y^5 | 4.385600E-06 | -3.060100E-05 | -8.000800E-04 | -4.361300E-04 | -2.912500E-05 | -2.461300E-05 | -5.057000E-05 |
| x^6 y^0 | 2.398200E-06 | -3.041000E-07 | -6.680300E-05 | -0.001231 | -9.315200E-07 | 7.376300E-07 | -1.213200E-05 |
| x^4 y^2 | 4.337500E-06 | 4.823500E-06 | 4.465900E-04 | 8.633800E-04 | -3.777900E-06 | 6.060000E-06 | -1.179200E-04 |
| x^2 y^4 | -4.687200E-06 | -2.650700E-06 | -2.140200E-04 | -4.238000E-04 | -7.036400E-06 | 9.670700E-06 | -6.155800E-05 |
| x^0 y^6 | -5.113900E-07 | -2.804800E-06 | -7.327400E-05 | 1.499800E-04 | -2.007000E-06 | 6.224200E-06 | 2.732300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 3.19 | 0 | 0 | decenter first |
| 5 | 0 | 0.1343658 | 38.6 | 0 | 0 | decenter first |
| 7 | 0 | 2.372507 | -138.38 | 0 | 0 | decenter first |
| 9 | 0 | -0.0096863 | 0 | 0 | 0 | decenter first |
| 11 | 0 | 0.0079967 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -0.0045737 | -160.32 | 0 | 0 | decenter first |
| 15 | 0 | -1.1295013 | -131.4 | 0 | 0 | decenter first |
| 17 | 0 | -2.1354264 | 27.94 | 0 | 0 | decenter first |
| 19 | 0 | -0.0319367 | 0.37 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x, from a ray close to the middle ray | (0, 0) | 4.98 | mm | 0.05 | printed | table 1 in text.md |
| fy | focal length in y, from a ray close to the middle ray | (0, 0) | 4.94 | mm | 0.05 | printed | table 1 in text.md |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height | place in x where the ray through the middle of the stop meets the image | (25.5, 0) | 2.24 | mm | 0.02 | printed | half the width of the picture, numerical data 1 in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the whole stop were traced to the image for all six fields. They meet within
  0.0014 to 0.0037 mm (rms diameter).
- The light must be aimed at the stop: the beam in front of the lens is an ellipse of 1.99 by 1.47
  mm, printed in the patent as 1.99 by 1.48 mm.
- The numbers were read by a program from the text of the patent and traced before they were taken.
