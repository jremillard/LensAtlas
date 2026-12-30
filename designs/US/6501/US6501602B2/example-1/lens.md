# Eyepiece for a head-worn display with freeform prisms, 23.39 mm

- lens: US6501602B2/example-1
- source: US6501602B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 23.39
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
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.01 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -128.64 | 8.4293744 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -13.3335554 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -128.64 | 5.4718161 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0.824885 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -26.1050993 | 1.5254 / 56.2 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 22.1654447 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -25.4889425 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.94 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.146200E-07 | 7.418400E-10 |
| 7 | 0 | 1.146200E-07 | 7.418400E-10 |

| term | surface 5 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.01109 | -0.016824 | -0.014429 | 0.012456 | -0.0059034 | -0.021061 |
| x^1 y^1 | -2.238500E-04 | 0.0082505 | 0.012722 | 7.599000E-04 | -6.631600E-04 |  |
| x^0 y^2 | -0.0083821 | 0.0089961 | -0.035076 | 0.0058004 | -0.013385 | 0.013211 |
| x^3 y^0 | -2.805300E-06 | -0.0019848 | 5.422500E-05 | -4.277900E-05 | 3.498000E-05 |  |
| x^2 y^1 | -1.666600E-05 | 0.0062149 | 0.0023627 | 9.624000E-05 | 1.232700E-05 |  |
| x^1 y^2 | 2.155400E-05 | -0.0014487 | 7.126900E-04 | -4.798800E-05 | 7.306600E-05 |  |
| x^0 y^3 | 3.746200E-05 | -2.670400E-04 | -2.531600E-04 | 2.093700E-05 | -1.125600E-04 |  |
| x^4 y^0 | -1.609800E-06 | -1.296000E-04 | 1.938600E-05 | 3.001000E-06 | 7.884900E-06 | 1.143200E-04 |
| x^3 y^1 | 8.235400E-07 |  | -4.290000E-04 | 3.493600E-06 | 5.232400E-06 |  |
| x^2 y^2 | -3.271300E-06 | -4.221100E-05 | -3.627200E-05 | -3.561700E-06 | 6.994600E-06 | -2.853500E-04 |
| x^1 y^3 | 3.061300E-07 |  | 7.088500E-05 | 1.895500E-06 | 1.904800E-06 |  |
| x^0 y^4 | -1.334900E-06 | 5.135100E-05 | -1.536500E-05 | -6.244200E-06 | 2.176300E-07 | -2.125100E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 2.62 | 10.53 | -8.6 | -3.59 | 0 | decenter first |
| 4 | -2.3568083 | -11.6873565 | 30.5619186 | -4.0112964 | -1.8386221 | decenter first |
| 6 | 1.2414725 | 5.8205021 | -30.7059441 | 2.5155358 | 3.625746 | decenter first |
| 8 | 1.5256188 | 7.5843666 | -54.8619668 | 1.2669768 | 2.935436 | decenter first |
| 10 | 0.1815349 | -0.022578 | -168.9752396 | -2.1752425 | 0.1530268 | decenter first |
| 12 | 3.0176384 | -2.7601904 | 10.5812976 | -3.5036759 | -0.2561469 | decenter first |
| 14 | 1.3265294 | -6.581936 | 29.3334038 | 10.5935526 | -2.39826 | decenter first |
| 16 | -4.2714256 | 5.6711845 | -167.0735754 | 6.180592 | -1.4155073 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.27 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.038 mm (rms diameter).
- Focal length: the patent prints none for this example. 23.39 mm was traced with a ray close to
  the axial ray (in y it is 26.21 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture. The spots prove this sign: they
  are more than ten times as large with the other one.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
