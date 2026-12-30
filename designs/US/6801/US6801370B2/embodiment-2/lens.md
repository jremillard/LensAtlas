# Endoscope lens with a deformable mirror, 1.6433 mm, embodiment 2

- lens: US6801370B2/embodiment-2
- source: US6801370B2
- example: Embodiment 2, numerical data 2 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for the tip of an endoscope, by Olympus. A bendable mirror folds the light by 90
degrees. Electrodes change the shape of the mirror, and this focuses the lens from 12 mm to 8 mm
without moving any lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so distances and radii change their sign. The
  material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i
  y^j. In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²),
  C15 (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror is turned by the printed 45 degrees. A coordinate break of the same angle before and
  after it makes the axis follow the middle ray.
- The terms of the deformable mirror change with the position. They are columns of the table in
  the System section.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

| position | object distance | C4 | C6 | C8 | C10 | C11 | C13 | C15 | C17 | C19 | C21 | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15.547 | 35.310 | 26.150 |
| 2 | 10 | -0.0012381 | -2.034800E-05 | 3.098800E-04 | 1.100400E-04 | 0.0017972 | 7.832800E-04 | 1.401300E-04 | -1.803400E-04 | -1.799200E-04 | -5.982100E-05 | 15.547 | 35.310 | 26.150 |
| 3 | 8 | 7.706500E-04 | 0.0031842 | 9.399900E-04 | 3.104100E-04 | 0.002197 | 8.840000E-04 | 9.711800E-05 | -3.606400E-04 | -1.801300E-04 | -4.486100E-05 | 15.547 | 35.310 | 26.150 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.46 | 1.883 / 40.78 |  |
| 2 | sphere | 0.642 | 0.75 | air |  |
| 3 | sphere | -5.6794 | 1.5 | 1.7725 / 49.6 |  |
| 4 | sphere | -1.3686 | 0.1 | air |  |
| 5 | sphere | infinity | 0 | air | stop |
| 6 | sphere | infinity | 0.4 | 1.52287 / 59.89 |  |
| 7 | sphere | infinity | 0.61 | air |  |
| 8 | sphere | infinity | 0.62 | 1.514 / 75 |  |
| 9 | sphere | infinity | 0.16 | air |  |
| 10 | sphere | 16.2257 | 1.3 | 1.6968 / 55.53 |  |
| 11 | sphere | -1.5 | 0.28 | 1.84666 / 23.78 |  |
| 12 | sphere | -4.8481 | 0.1 | air |  |
| 13 | sphere | infinity | 0.4 | 1.52287 / 59.89 |  |
| 14 | sphere | infinity | 0.84 | air |  |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 17 | coordinate break |  | -2.7265 |  |  |
| 18 | sphere | infinity | -0.5 | 1.52287 / 59.89 |  |
| 19 | sphere | infinity | -0.317 | air |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 16 |
|---|---|
| K | 0 |
| x^2 y^0 | C4 |
| x^0 y^2 | C6 |
| x^2 y^1 | C8 |
| x^0 y^3 | C10 |
| x^4 y^0 | C11 |
| x^2 y^2 | C13 |
| x^0 y^4 | C15 |
| x^4 y^1 | C17 |
| x^2 y^3 | C19 |
| x^0 y^5 | C21 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 15 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 17 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, light from infinity, flat mirrors | position 1 | 1.6433 | mm | 0.01 | printed | numerical data 2 |

## Printed but not compared

- The conditions (deformation of the mirrors, ratios of the terms).
- The curves of the aberrations in the drawings.
- The angle of view, 2ω = 131.44 degrees. The calculated angle for the printed image height 1.196
  mm is smaller; the patent does not say from which point it counts the angle.

## Notes

- Positions 1 to 3: far, middle and near object. Only the shape of the mirror changes.
- Field: the angles here lead to 0.8 and 0.6 of the printed image height, 1.196 mm, a picture of
  4:3. They are calculated.
- Aperture: the F-number is printed in the text before the table. The diameter of the bundle is
  taken as focal length divided by F-number.
- Side of the fold: the signs of the angles in the patent are not the ones used here. The side was
  chosen with rays: with it the terms of the mirrors give a sharp picture for the near object.
- Check: a separate trace of this file. The light of a point in the middle of the picture meets
  within 0.0008, 0.0006, 0.0052 mm at positions 1 to 3, root mean square, and at 0.7 of the field
  within 0.0008, 0.0005, 0.0058 mm.
- Position 3 is less sharp than positions 1 and 2 (0.005 against 0.001 mm). C4 and C6 are positive
  there and C4 is negative at position 2, so a minus sign may be lost in the text. No single
  change proves itself, so the values stand as printed.
