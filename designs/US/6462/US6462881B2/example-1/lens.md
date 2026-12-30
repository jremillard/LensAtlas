# Eyepiece for a head-worn display with freeform prisms, 21.23 mm

- lens: US6462881B2/example-1
- source: US6462881B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.23
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms with free curved faces and a small display that works by reflection (its light
comes from the front). The faces are placed so that the light of the lamp does not reach the eye
as a ghost. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Field: not given.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.63 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -28.5 | 2.7792187 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.2222932 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -28.5 | 5.2560214 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.6583522 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 15.5155891 | 1.4924 / 57.6 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -9.0105852 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 12.6855939 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 5.5565747 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.15707 | 2.489700E-05 | -1.105000E-07 | 2.707800E-10 |
| 7 | 0.15707 | 2.489700E-05 | -1.105000E-07 | 2.707800E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.017881 | 0.01461 | 0.084056 | -0.015886 | 0.012135 | -0.023445 |
| x^0 y^2 | -0.019267 | -0.048999 | 0.037294 | -0.01157 | 0.0077032 | -0.038448 |
| x^2 y^1 | -1.833200E-06 | 0.0054863 | 0.0015744 | 3.704300E-04 | -7.768600E-04 | 3.528700E-04 |
| x^0 y^3 | 6.410000E-05 |  |  | 1.091400E-04 | -8.965400E-04 |  |
| x^4 y^0 | -4.332300E-06 | -4.575600E-04 | 1.136600E-04 | -3.666300E-05 | -3.500700E-05 | 1.140400E-05 |
| x^2 y^2 | -8.314000E-06 | -3.502700E-04 | -3.618600E-04 | 3.776800E-05 | 2.045300E-05 | 3.900900E-04 |
| x^0 y^4 | -6.799200E-06 | 8.415400E-05 | 1.144600E-04 | 1.453600E-05 | 1.021500E-05 | 1.695800E-04 |
| x^4 y^1 | 2.218400E-07 | -6.692800E-05 | -8.061700E-05 |  | -3.189700E-06 | 3.959700E-06 |
| x^2 y^3 | -1.781600E-08 | -3.794000E-05 | -7.977300E-05 |  | 1.072200E-05 | 4.393300E-05 |
| x^0 y^5 | 9.515600E-08 |  |  |  | 4.566700E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.48 | -10.52 | 0 | 0 | decenter first |
| 4 | 0 | -12.0906552 | 42.54 | 0 | 0 | decenter first |
| 6 | 0 | 7.0294183 | -42.54 | 0 | 0 | decenter first |
| 8 | 0 | 7.7099571 | -47.6 | 0 | 0 | decenter first |
| 10 | 0 | -0.7350293 | 7.34 | 0 | 0 | decenter first |
| 12 | 0 | 3.9375366 | 13 | 0 | 0 | decenter first |
| 14 | 0 | 4.5676969 | 48.82 | 0 | 0 | decenter first |
| 16 | 0 | -3.1898132 | 9.05 | 0 | 0 | decenter first |
| 18 | 0 | -3.1106074 | 13.25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.015 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.23 mm was traced with a ray close to
  the axial ray (in y it is 21.99 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture. The spots prove this sign: they
  are more than ten times as large with the other one.
- Aperture: the text prints no pupil size. The rays for the check were traced with 4 mm.
- Field: the text prints no angles. The rays for the check went to 10 degrees in x and 7.5 degrees
  in y.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
