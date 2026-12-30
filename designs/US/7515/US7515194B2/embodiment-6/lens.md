# Camera lens with two freeform prisms, 3.68 mm

- lens: US7515194B2/embodiment-6
- source: US7515194B2
- example: Sixth embodiment, numerical data 6, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.37
- half_field_deg: 31.43
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus from the patent "Image pickup optical system". One prism in front of
the stop and one behind it fold the light. All their faces are free curved faces without an axis of
rotation. The cone of light is wider in x than in y: the F-number is 2.37 in x and 3.29 in y.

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
- Stop: surface 10, a circle of 1.32 diameter. The size was calculated from the F-numbers.
- Entrance pupil diameter 1.553. This is in x. In y it is 1.119. Rays are aimed at the stop, which
  cuts the light to this ellipse.
- Fields, field angle in deg as (x, y): (0, 0), (26.05, 0), (0, 20.15), (0, -20.15), (26.05, 20.15),
  (26.05, -20.15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane, 3.6 wide in x and 2.7 in y.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.4950 / 65 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 0.2 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.7797676 | 1.6069 / 27 | entrance of the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -1.9845214 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.6165631 | air | exit of the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.1019011 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.2977633 | 1.5256 / 56.4 | entrance of the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.406932 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 2.7686252 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -0.59 | air | exit of the prism, surface 10 in the patent |
| 19 | sphere | infinity | -0.3 | 1.5163 / 64.1 | cover glass, surface 11 in the patent |
| 20 | sphere | infinity | -0.63 | air | surface 12 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0 | 0 | 0.022629 | 0.024608 | 0 | 0 | 0.07531 |
| x^2 y^0 | 0.028452 | -0.0045912 | 0.055597 | -0.13156 | 0.038391 | 0.026652 | -0.03453 |
| x^0 y^2 | 0.063876 | 0.027647 | 0.025883 | 0.091771 | 0.036846 | -0.0055454 | 0.077 |
| x^2 y^1 | -0.0015409 | -0.0020474 | -0.0090217 | 0.0097903 | 0.001719 | -3.459200E-04 | 0.0012294 |
| x^0 y^3 | -0.0011435 | 0.0020441 | 0.0044606 | 7.888000E-04 | 3.718000E-04 | 0.0013102 | 0.0066512 |
| x^4 y^0 | 8.158300E-04 | 1.710500E-04 | 0.0034339 | -0.002602 | 4.752400E-05 | 1.242500E-04 | -0.003368 |
| x^2 y^2 | 0.0017977 | -2.879900E-04 | 0.034994 | 0.028903 | 4.125200E-04 | -4.279400E-04 | -0.0023508 |
| x^0 y^4 | 6.901500E-04 | 2.694300E-04 | -5.153800E-04 | -0.0010784 | 4.877500E-05 | -4.672900E-04 | -0.001687 |
| x^4 y^1 | -1.203000E-05 | 1.667300E-05 | 6.329400E-04 | 3.468100E-04 | -1.333800E-05 | -6.813000E-05 | -5.627800E-04 |
| x^2 y^3 | 2.107100E-05 | 5.108000E-05 | -1.133600E-04 | 1.944500E-05 | 6.579200E-05 | 1.082700E-04 | 7.659700E-04 |
| x^0 y^5 | -8.331200E-05 | 2.682600E-05 | -4.387500E-04 | -3.320300E-04 | 2.071200E-06 | 1.288400E-04 | 0.0015079 |
| x^6 y^0 | 2.364900E-06 | -7.589600E-06 | -6.596000E-04 | 9.154100E-04 | 2.417200E-06 | -5.150200E-06 | -4.994400E-05 |
| x^4 y^2 | 5.101600E-05 | -5.356600E-06 | 0.0080231 | 0.010214 | 1.257400E-05 | -2.115400E-05 | 7.439300E-04 |
| x^2 y^4 | 1.346100E-05 | 9.659400E-06 | 7.352900E-04 | -0.0010105 | -2.609000E-05 | 2.749400E-06 | 2.050800E-04 |
| x^0 y^6 | 3.158500E-05 | 4.028800E-07 | 8.658000E-04 | 3.672700E-04 | -1.886100E-05 | 1.332400E-06 | -2.732700E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -1.26 | 0 | 0 | decenter first |
| 5 | 0 | -0.0411353 | 41.74 | 0 | 0 | decenter first |
| 7 | 0 | 1.7244636 | -139.53 | 0 | 0 | decenter first |
| 9 | 0 | -0.0070711 | 0 | 0 | 0 | decenter first |
| 11 | 0 | 0.0040214 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -0.0364765 | -160.28 | 0 | 0 | decenter first |
| 15 | 0 | -0.8388554 | -129.98 | 0 | 0 | decenter first |
| 17 | 0 | -1.6460603 | -150.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height | place in x where the ray through the middle of the stop meets the image | (26.05, 0) | 1.8 | mm | 0.02 | printed | half the width of the picture, Dx in table 2 of text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the whole stop were traced to the image for all six fields. They meet within
  0.0022 to 0.0055 mm (rms diameter).
- The light must be aimed at the stop. The patent does not print its size. The diameter 1.32 gives
  the pupil of focal length divided by F-number in both directions: traced 1.56 by 1.13 mm, wanted
  1.553 by 1.119 mm.
- The printed focal length of 3.68 mm is half the width of the picture (1.8 mm) divided by the
  tangent of the half field in x. Rays close to the middle ray give 3.81 mm in x and 3.78 mm in y.
- The size of the picture, 3.6 by 2.7 mm, is taken from Dx and Dy of table 2.
- The patent also prints a second distance in front of the cover glass for a near object ("near
  point of 100 m"). Only the setting for infinity is given here.
- The numbers were read by a program from the text of the patent and traced before they were taken.
