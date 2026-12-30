# Eyepiece for a head-worn display with freeform prisms, 23.45 mm

- lens: US6501602B2/example-2
- source: US6501602B2
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 23.45
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms with free curved faces and one small display for both eyes. The light path is
not in one plane: it turns sideways as well. By Olympus, from the patent "Image display apparatus
having three-dimensionally decentered optical path".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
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
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5), (-10, 0), (-10, 7.5), (-10, -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -91.98 | 7.7202699 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.7941399 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -91.98 | 6.2954924 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.8078746 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -26.8832898 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 22.5503322 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -26.8890865 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.95 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.639400E-06 | -5.043500E-10 |
| 7 | 0 | 1.639400E-06 | -5.043500E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.011799 | -0.029416 | 0.05572 | 0.011679 | -0.0071389 | -0.04926 |
| x^1 y^1 |  |  | -0.0031204 | 3.306600E-04 | -0.0010958 |  |
| x^0 y^2 | -0.0090172 | 0.030567 | -0.059563 | 0.0038132 | -0.014247 | -0.017011 |
| x^3 y^0 |  |  | -0.0014157 | -7.453500E-06 | 3.756500E-05 |  |
| x^2 y^1 | -4.200300E-05 | 0.0099155 | 0.0029007 | 1.712900E-04 | 7.821600E-05 |  |
| x^1 y^2 |  |  | -2.026400E-04 | -1.773300E-05 | -3.061700E-05 |  |
| x^0 y^3 | 4.973300E-05 | -6.047900E-04 | -3.730100E-04 | -5.493800E-05 | -1.043800E-04 |  |
| x^4 y^0 | -2.639900E-06 | 0.004082 | -0.0042124 | 5.099600E-06 | 1.301000E-05 | 4.550000E-04 |
| x^3 y^1 |  |  | 5.167600E-04 | -3.451500E-06 | -6.442600E-06 |  |
| x^2 y^2 | -1.883400E-06 | 2.593600E-04 | 5.721600E-05 | -1.072500E-08 | -3.316400E-08 | 3.215500E-04 |
| x^1 y^3 |  |  | -7.460400E-05 | 4.679500E-07 | 2.730800E-07 |  |
| x^0 y^4 | -1.267300E-06 | -3.373900E-05 | 2.432400E-05 | -9.206000E-08 | -8.368300E-07 | -5.631700E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.67 | -11.27 | 0 | 0 | decenter first |
| 4 | 0 | -10.07303 | 30.86 | 0 | 0 | decenter first |
| 6 | 0 | 4.6868714 | -30.86 | 0 | 0 | decenter first |
| 8 | 0 | 8.2079276 | -55.17 | 0 | 0 | decenter first |
| 10 | 0 | -0.0513669 | -174.27 | 0 | 0 | decenter first |
| 12 | 0 | -0.5183923 | 16.59 | 4.54 | 0 | decenter first |
| 14 | 1.7906457 | -7.2167516 | 30.8090395 | 3.9450402 | 2.3454293 | decenter first |
| 16 | 0.0987887 | 6.1872261 | -166.8109715 | 7.6356735 | -1.7835203 | decenter first |
| 18 | 0 | 0 | 0 | 0 | 6.75 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.17 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Read by meaning: the text of the patent writes C_8 twice in the lists of surfaces 8 and 9, the
  first time where C_6 must stand (-1.4247 x 10^-2 and -1.7011 x 10^-2). Read as C_6, the picture
  is sharp and in the middle of the display.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.010 to
  0.113 mm (rms diameter).
- Focal length: the patent prints none for this example. 23.45 mm was traced with a ray close to
  the axial ray (in y it is 27.11 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
