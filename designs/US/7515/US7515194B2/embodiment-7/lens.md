# Camera lens with two freeform prisms, 3.6 mm

- lens: US7515194B2/embodiment-7
- source: US7515194B2
- example: Seventh embodiment, numerical data 7, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.22
- half_field_deg: 31.99
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus from the patent "Image pickup optical system". One prism in front of
the stop and one behind it fold the light. All their faces are free curved faces without an axis of
rotation. The cone of light is wider in x than in y: the F-number is 2.22 in x and 3.46 in y.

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
- Stop: surface 10, a circle of 1.33 diameter. The size was calculated from the F-numbers.
- Entrance pupil diameter 1.622. This is in x. In y it is 1.04. Rays are aimed at the stop, which
  cuts the light to this ellipse.
- Fields, field angle in deg as (x, y): (0, 0), (26.55, 0), (0, 20.55), (0, -20.55), (26.55, 20.55),
  (26.55, -20.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane, 3.6 wide in x and 2.7 in y.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.4950 / 65 | cover glass, surface 1 in the patent |
| 2 | sphere | infinity | 0.55 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.3388927 | 1.5256 / 56.4 | entrance of the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -2.2145894 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.5544363 | air | exit of the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | 0.1004653 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.3672926 | 1.5256 / 56.4 | entrance of the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.4031188 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 2.8204498 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -0.7366671 | air | exit of the prism, surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -0.3 | 1.5163 / 64.1 | cover glass, surface 11 in the patent |
| 21 | sphere | infinity | -0.63 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 | 0 | 0 | -0.079977 | -0.012988 | 0 | 0 | 0 |
| x^2 y^0 | 0.035525 | -0.0045713 | 0.054975 | -0.18658 | 0.039523 | 0.029229 | -0.08492 |
| x^0 y^2 | 0.1089 | 0.047296 | -0.060112 | -0.0079727 | 0.051276 | -0.025012 | 0.084762 |
| x^2 y^1 | -0.0082348 | -0.004323 | -0.009332 | 0.0049383 | -5.643500E-04 | -0.0049101 | -0.020467 |
| x^0 y^3 | -0.0052575 | 0.0036394 | 0.031164 | 0.02496 | -1.987100E-04 | 0.0024086 | 0.014547 |
| x^4 y^0 | 5.743100E-04 | 1.077600E-04 | -0.016822 | -0.02814 | 2.244800E-04 | -1.664700E-05 | -0.0063987 |
| x^2 y^2 | 0.0027485 | -2.974300E-04 | 0.032799 | 0.026177 | 2.622200E-04 | 5.425700E-04 | -1.307000E-04 |
| x^0 y^4 | 0.003299 | 5.799600E-04 | 0.010891 | 0.0051729 | 4.336300E-04 | -0.0013336 | -0.0038037 |
| x^4 y^1 | 1.442300E-04 | 2.202700E-04 | 0.0076218 | 0.0067773 | 2.536900E-05 | 2.110200E-05 | 9.080400E-04 |
| x^2 y^3 | -7.678000E-06 | 4.897100E-04 | 0.011995 | 0.0093135 | -3.689200E-05 | -2.166200E-04 | 0.0023274 |
| x^0 y^5 | -2.726700E-04 | 3.313200E-04 | 0.0030746 | 7.720400E-04 | -2.613200E-05 | 2.651000E-04 | 0.0015751 |
| x^6 y^0 | -1.465600E-05 | 7.301400E-06 | -0.0053778 | -0.0052524 | -2.941400E-07 | -1.721000E-06 | -2.192700E-04 |
| x^4 y^2 | 9.760700E-05 | 3.639700E-05 | 0.0042974 | 0.013153 | 1.713200E-05 | -2.649100E-05 | -2.352200E-04 |
| x^2 y^4 | 1.864600E-04 | 9.905900E-05 | 0.0010294 | 1.206100E-04 | 1.985300E-05 | 1.376300E-05 | -5.699400E-04 |
| x^0 y^6 | 1.620700E-04 | 4.626800E-05 | 9.846000E-04 | 2.909900E-04 | 1.633800E-06 | -2.209300E-05 | -3.909100E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 3.37 | 0 | 0 | decenter first |
| 5 | 0 | 0.0876403 | 37.82 | 0 | 0 | decenter first |
| 7 | 0 | 1.8624698 | -138.38 | 0 | 0 | decenter first |
| 9 | 0 | 0.0006115 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -0.0025946 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 0.0235747 | -161.59 | 0 | 0 | decenter first |
| 15 | 0 | -0.8078491 | -129.99 | 0 | 0 | decenter first |
| 17 | 0 | -1.7197566 | -145.79 | 0 | 0 | decenter first |
| 19 | 0 | -0.0701545 | -5.44 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | place of the image in the table |
| height | place in x where the ray through the middle of the stop meets the image | (26.55, 0) | 1.8 | mm | 0.02 | printed | half the width of the picture, Dx in table 2 of text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the whole stop were traced to the image for all six fields. They meet within
  0.0040 to 0.0084 mm (rms diameter).
- The light must be aimed at the stop. The patent does not print its size. The diameter 1.33 gives
  the pupil of focal length divided by F-number in both directions: traced 1.63 by 1.05 mm, wanted
  1.622 by 1.04 mm.
- The printed focal length of 3.6 mm is half the width of the picture (1.8 mm) divided by the
  tangent of the half field in x. Rays close to the middle ray give 3.87 mm in x and 3.56 mm in y.
- The size of the picture, 3.6 by 2.7 mm, is taken from Dx and Dy of table 2.
- Surface 10 has a tilt of 174.56 degrees. The cover glass and the image behind it have no tilt of
  their own. Tilted like surface 10, the picture is off its middle by 0.127 mm and blurred by up to
  0.04 mm; at right angles to the light (180 degrees, as in the fourth and sixth embodiments) it is
  off by 0.022 mm and blurred by less than 0.01 mm. So 180 degrees are used.
- The numbers were read by a program from the text of the patent and traced before they were taken.
