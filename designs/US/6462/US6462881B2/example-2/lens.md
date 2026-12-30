# Eyepiece for a head-worn display with freeform prisms, 18.15 mm

- lens: US6462881B2/example-2
- source: US6462881B2
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 18.15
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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4 mm for drawings.
- Field: not given.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.75 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.838314 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.501598 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.0059627 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -15.015168 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 10.1348832 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -12.7159372 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -3.1260806 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.022937 | -0.016635 | -0.022937 | -0.0084955 | 0.0094722 | -0.017515 | 0.066453 |
| x^0 y^2 | -0.0026564 | -0.0089711 | -0.0026564 | -0.010326 | 0.013989 | -0.010492 | -0.011481 |
| x^2 y^1 | -7.056800E-04 | -4.504300E-05 | -7.056800E-04 | -2.205700E-04 | 1.402900E-05 | 3.113300E-04 | 0.0012294 |
| x^0 y^3 | 1.291600E-04 | 1.980800E-04 | 1.291600E-04 | -1.076100E-04 | -4.856700E-05 | 6.521200E-04 | 9.981000E-04 |
| x^4 y^0 | 1.850600E-06 | -3.262200E-06 | 1.850600E-06 | -2.535600E-06 | -1.820200E-05 | -1.724300E-06 | -2.555700E-04 |
| x^2 y^2 | -1.122000E-05 | 1.568300E-06 | -1.122000E-05 | -2.706600E-05 | -2.237400E-05 | -4.033100E-05 | -0.0010173 |
| x^0 y^4 | -2.209200E-06 | -4.788900E-06 | -2.209200E-06 | 1.265600E-05 | 1.451700E-05 | 6.997900E-06 | 6.222100E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.23 | -3.55 | 0 | 0 | decenter first |
| 4 | 0 | -7.6681394 | 25.91 | 0 | 0 | decenter first |
| 6 | 0 | 3.9092884 | -25.91 | 0 | 0 | decenter first |
| 8 | 0 | 12.3522178 | 4.15 | 0 | 0 | decenter first |
| 10 | 0 | 19.5138344 | 28.92 | 0 | 0 | decenter first |
| 12 | 0 | 4.4056603 | -44.5 | 0 | 0 | decenter first |
| 14 | 0 | -4.889319 | -24.45 | 0 | 0 | decenter first |
| 16 | 0 | 0.2919251 | 2.16 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.020 mm (rms diameter).
- Focal length: the patent prints none for this example. 18.15 mm was traced with a ray close to
  the axial ray (in y it is 17.83 mm).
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
