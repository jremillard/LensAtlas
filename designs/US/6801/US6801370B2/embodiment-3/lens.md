# Endoscope lens with two deformable mirrors, 1.8884 mm, embodiment 3

- lens: US6801370B2/embodiment-3
- source: US6801370B2
- example: Embodiment 3, numerical data 3 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for the tip of an endoscope, by Olympus. Two bendable mirrors fold the light and
turn it back into its first direction. Electrodes change the shape of the mirrors, and this
focuses the lens from 12 mm to 2 mm without moving any lens.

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
- The terms of the deformable mirrors change with the position. They are columns of the table in
  the System section. The letter a is for the first, b for the second mirror.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 19, plane.

| position | object distance | C4a | C6a | C8a | C10a | C11a | C13a | C15a | C17a | C19a | C21a | C4b | C6b | C8b | C10b | C11b | C13b | C15b | C17b | C19b | C21b | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 6.000300E-04 | 6.008100E-04 | 0.0012005 | 2.005400E-04 | -0.0032172 | -8.031800E-04 | 6.982100E-04 | 3.002000E-04 | 2.001600E-04 | -1.999600E-04 | -6.000700E-04 | -6.005500E-04 | 0.0011996 | 1.999200E-04 | 0.0031969 | 7.996300E-04 | -7.003500E-04 | 3.000600E-04 | 2.000000E-04 | -1.999900E-04 | 10.213 | 30.390 | 22.560 |
| 2 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.213 | 30.390 | 22.560 |
| 3 | 2 | -0.0062994 | -0.0030007 | -0.0018006 | -0.0012997 | -0.0017007 | 0.0022997 | 9.897700E-05 | -1.497300E-04 | -3.982100E-04 | -9.950600E-05 | 0.0063027 | 0.0030008 | -0.0017996 | -0.0013001 | 0.0017003 | -0.0023002 | -1.003100E-04 | -1.499300E-04 | -4.015100E-04 | -1.002000E-04 | 10.213 | 30.390 | 22.560 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.4092 | 1.51633 / 64.14 |  |
| 2 | sphere | 0.7817 | 0.7444 | air |  |
| 3 | sphere | 8.607 | 0.4677 | 1.883 / 40.76 |  |
| 4 | sphere | infinity | 0.4264 | air |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 7 | coordinate break |  | -0.5 |  |  |
| 8 | sphere | infinity | -0.55 | air | stop |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 11 | coordinate break |  | 0.7823 |  |  |
| 12 | sphere | infinity | 0.5087 | 1.883 / 40.76 |  |
| 13 | sphere | -5.12 | 0.1457 | air |  |
| 14 | sphere | 9.263 | 1.3375 | 1.883 / 40.76 |  |
| 15 | sphere | -9.2841 | 1.1182 | air |  |
| 16 | sphere | infinity | 0.4766 | 1.51633 / 64.14 |  |
| 17 | sphere | infinity | 0.5693 | 1.52287 / 59.89 |  |
| 18 | sphere | infinity | 3.9128 | air |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 10 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | C4a | C4b |
| x^0 y^2 | C6a | C6b |
| x^2 y^1 | C8a | C8b |
| x^0 y^3 | C10a | C10b |
| x^4 y^0 | C11a | C11b |
| x^2 y^2 | C13a | C13b |
| x^0 y^4 | C15a | C15b |
| x^4 y^1 | C17a | C17b |
| x^2 y^3 | C19a | C19b |
| x^0 y^5 | C21a | C21b |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 9 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length, light from infinity, flat mirrors | position 2 | 1.8884 | mm | 0.01 | printed | numerical data 3 |

## Printed but not compared

- The conditions (deformation of the mirrors, ratios of the terms).
- The curves of the aberrations in the drawings.
- The angle of view, 2ω = 110.96 degrees. The calculated angle for the printed image height 1.134
  mm is smaller; the patent does not say from which point it counts the angle.

## Notes

- Positions 1 to 3: far, middle and near object. Only the shape of the mirrors changes.
- Field: the angles here lead to 0.8 and 0.6 of the printed image height, 1.134 mm, a picture of
  4:3. They are calculated.
- Aperture: the F-number is printed in the text before the table. The diameter of the bundle is
  taken as focal length divided by F-number.
- Side of the fold: the signs of the angles in the patent are not the ones used here. The side was
  chosen with rays: with it the terms of the mirrors give a sharp picture for the near object.
- Check: a separate trace of this file. The light of a point in the middle of the picture meets
  within 0.0079, 0.0064, 0.0022 mm at positions 1 to 3, root mean square, and at 0.7 of the field
  within 0.0079, 0.0066, 0.0061 mm.
- The two groups have exactly the printed focal lengths, -1.9704 and 2.9396 mm. The whole lens
  calculates to 1.8964 mm, 0.4 % longer than printed.
