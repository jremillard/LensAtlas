# Camera lens with two freeform prisms, 3.6 mm

- lens: US7515194B2/embodiment-5
- source: US7515194B2
- example: Fifth embodiment, numerical data 5, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.32
- half_field_deg: 31.99
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus from the patent "Image pickup optical system". One prism in front of
the stop and one behind it fold the light. All their faces are free curved faces without an axis of
rotation. The cone of light is wider in x than in y: the F-number is 2.32 in x and 3.33 in y.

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
- Stop: surface 10, a circle of 1.27 diameter. The size was calculated from the F-numbers.
- Entrance pupil diameter 1.552. This is in x. In y it is 1.081. Rays are aimed at the stop, which
  cuts the light to this ellipse.
- Fields, field angle in deg as (x, y): (0, 0), (26.55, 0), (0, 20.55), (0, -20.55), (26.55, 20.55),
  (26.55, -20.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane, 3.6 wide in x and 2.7 in y.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.4950 / 65 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 0.6 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.3598919 | 1.6069 / 27 | entrance of the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -2.0827998 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.5731428 | air | exit of the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.1004938 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.59727 | 1.5256 / 56.4 | entrance of the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.8227382 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 3.1146931 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -0.3499692 | air | exit of the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -0.3 | 1.5163 / 64.1 | cover glass, surface 11 in the patent |
| 21 | sphere | infinity | -0.63 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0 | 0 | -0.023496 | 6.414800E-04 | 0 | 0 | 0 |
| x^2 y^0 | 0.038146 | -0.0034777 | 0.065011 | -0.14331 | 0.038317 | 0.024313 | 0.036652 |
| x^0 y^2 | 0.070327 | 0.027607 | 0.039086 | 0.095488 | 0.032015 | 0.0041385 | 0.047583 |
| x^2 y^1 | -0.0023379 | -0.001975 | -0.0017772 | 0.023481 | 0.0027664 | 0.0014275 | 0.0099572 |
| x^0 y^3 | -0.0021866 | 0.0021459 | 0.012822 | 0.0042176 | 1.518300E-04 | -2.631100E-04 | -0.0054494 |
| x^4 y^0 | 8.207700E-04 | 7.017200E-05 | -0.003214 | -0.015076 | 9.019300E-05 | 1.769400E-04 | -0.013005 |
| x^2 y^2 | 0.0019776 | -4.757900E-04 | 0.041631 | 0.032706 | 4.206000E-04 | -5.987200E-04 | -0.0057962 |
| x^0 y^4 | 3.882300E-04 | -8.739400E-06 | 0.0013025 | -0.001734 | 1.610100E-04 | -3.533200E-04 | -0.0036521 |
| x^4 y^1 | 8.176100E-05 | 1.330600E-04 | 0.0064121 | 0.0064019 | 3.038400E-05 | -1.810700E-05 | 3.701200E-05 |
| x^2 y^3 | -2.531900E-06 | -7.463900E-05 | -0.0044174 | -0.004684 | -9.191300E-06 | 3.870500E-05 | 8.948300E-05 |
| x^0 y^5 | -6.638400E-05 | -5.218900E-05 | -9.182700E-04 | -3.819300E-04 | -2.173700E-05 | 4.339700E-05 | 0.0014815 |
| x^6 y^0 | -1.685200E-05 | -6.823800E-07 | -0.0046805 | -2.102600E-04 | -2.363500E-06 | -7.153100E-07 | 6.814000E-04 |
| x^4 y^2 | 5.477600E-05 | 3.006100E-05 | 0.0072297 | 0.011371 | 1.645700E-05 | -1.681300E-05 | 3.667000E-04 |
| x^2 y^4 | -1.735000E-05 | -1.412400E-05 | -0.0018259 | -0.0017086 | -2.501000E-05 | -4.167700E-06 | 0.0015744 |
| x^0 y^6 | 1.271300E-05 | -8.812700E-06 | 2.240700E-04 | 0.0011775 | -1.015100E-05 | -1.759200E-06 | 3.856300E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.64 | 0 | 0 | decenter first |
| 5 | 0 | 0.0375543 | 40.28 | 0 | 0 | decenter first |
| 7 | 0 | 1.8257451 | -138.2 | 0 | 0 | decenter first |
| 9 | 0 | -0.0027108 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -0.0009987 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -0.0029006 | -161.56 | 0 | 0 | decenter first |
| 15 | 0 | -0.9466516 | -132.02 | 0 | 0 | decenter first |
| 17 | 0 | -1.7650741 | -149.38 | 0 | 0 | decenter first |
| 19 | 0 | -0.0046424 | -0.76 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height | place in x where the ray through the middle of the stop meets the image | (26.55, 0) | 1.8 | mm | 0.02 | printed | half the width of the picture, Dx in table 2 of text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the whole stop were traced to the image for all six fields. They meet within
  0.0023 to 0.0042 mm (rms diameter).
- The light must be aimed at the stop. The patent does not print its size. The diameter 1.27 gives
  the pupil of focal length divided by F-number in both directions: traced 1.55 by 1.08 mm, wanted
  1.552 by 1.081 mm.
- The printed focal length of 3.6 mm is half the width of the picture (1.8 mm) divided by the
  tangent of the half field in x. Rays close to the middle ray give 3.64 mm in x and 3.71 mm in y.
- The size of the picture, 3.6 by 2.7 mm, is taken from Dx and Dy of table 2.
- Surface 10 has a tilt of 179.24 degrees. The cover glass and the image behind it have no tilt of
  their own. Tilted like surface 10, the picture is off its middle by 0.024 mm and blurred by up to
  0.007 mm; at right angles to the light (180 degrees, as in the fourth and sixth embodiments) it is
  off by 0.008 mm and sharper (0.004 mm). So 180 degrees are used.
- The patent also prints a second distance in front of the cover glass for a near object ("near
  point of 100 m"). Only the setting for infinity is given here.
- The numbers were read by a program from the text of the patent and traced before they were taken.
