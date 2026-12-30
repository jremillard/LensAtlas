# Endoscope lens with two deformable mirrors, 2.0728 mm, embodiment 1

- lens: US6801370B2/embodiment-1
- source: US6801370B2
- example: Embodiment 1, numerical data 1 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for the tip of an endoscope, by Olympus. Two bendable mirrors fold the light and
turn it back into its first direction. Electrodes change the shape of the mirrors, and this
focuses the lens from 20 mm to 12.5 mm without moving any lens.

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
- Stop: surface 6.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

| position | object distance | C4a | C6a | C8a | C10a | C11a | C13a | C15a | C17a | C19a | C21a | C4b | C6b | C8b | C10b | C11b | C13b | C15b | C17b | C19b | C21b | F-number | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8.294 | 31.280 | 23.320 |
| 2 | 16 | -3.918800E-04 | -6.498000E-05 | -1.802000E-04 | -7.815300E-05 | 8.801700E-04 | 4.896000E-04 | 3.608600E-05 | -2.787100E-04 | 1.604600E-04 | 1.492300E-05 | 0.0013997 | -1.596400E-04 | 6.796100E-04 | 3.049000E-04 | 2.801500E-04 | -8.200000E-04 | -7.079100E-05 | -7.493700E-05 | -9.527200E-05 | -6.002900E-06 | 8.294 | 31.280 | 23.320 |
| 3 | 12.5 | -0.001067 | 1.192500E-04 | -4.795600E-04 | -6.001900E-05 | 7.205100E-04 | 5.195100E-04 | 7.500400E-05 | 4.499100E-04 | 1.500610E-04 | 1.000200E-06 | 0.0013082 | 4.847500E-04 | 5.517000E-04 | 4.497200E-04 | -1.495000E-04 | -9.827200E-04 | -1.801300E-04 | 2.993500E-05 | -9.508600E-04 | -1.100000E-05 | 8.294 | 31.280 | 23.320 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3937 | 1.51633 / 64.14 |  |
| 2 | sphere | 1.3153 | 1.8828 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 5 | coordinate break |  | -1 |  |  |
| 6 | sphere | infinity | -0.292 | air | stop |
| 7 | sphere | -13.6792 | -1.2723 | 1.883 / 40.76 |  |
| 8 | sphere | 2.2509 | -0.0304 | air |  |
| 9 | sphere | infinity | -1.4092 | 1.51633 / 64.14 |  |
| 10 | sphere | 1.8589 | -0.467 | 1.84666 / 23.78 |  |
| 11 | sphere | 14.9921 | -0.5 | air |  |
| 12 | sphere | infinity | -1 | air |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | mirror | deformable mirror |
| 15 | coordinate break |  | 1.701 |  |  |
| 16 | sphere | infinity | 0.4 | 1.52287 / 59.89 |  |
| 17 | sphere | infinity | 0.02 | air |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 14 |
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
| 3 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 13 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 15 | 0 | 0 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, light from infinity, flat mirrors | position 1 | 2.0728 | mm | 0.01 | printed | numerical data 1 |

## Printed but not compared

- The conditions (deformation of the mirrors, ratios of the terms).
- The curves of the aberrations in the drawings.
- The angle of view, 2ω = 96.1 degrees. The calculated angle for the printed image height 1.311 mm
  is smaller; the patent does not say from which point it counts the angle.

## Notes

- Positions 1 to 3: far, middle and near object. Only the shape of the mirrors changes.
- Field: the angles here lead to 0.8 and 0.6 of the printed image height, 1.311 mm, a picture of
  4:3. They are calculated.
- Aperture: the F-number is printed in the text before the table. The diameter of the bundle is
  taken as focal length divided by F-number.
- Side of the fold: the signs of the angles in the patent are not the ones used here. The side was
  chosen with rays: with it the terms of the mirrors give a sharp picture for the near object.
- Check: a separate trace of this file. The light of a point in the middle of the picture meets
  within 0.0021, 0.0030, 0.0049 mm at positions 1 to 3, root mean square, and at 0.7 of the field
  within 0.0020, 0.0030, 0.0048 mm.
- Distance behind surface 9 in the patent: the table prints 1.5000. The patent also prints the
  distance from this surface to the image, 3.621 mm, but the table adds up to 4.621. With 0.5000
  the sum is right and the picture is sharp at all three positions (0.002 to 0.005 mm); with
  1.5000 it is blurred at all three (0.04 mm). The other flat distance, 1.0000 behind surface 10,
  could be the wrong one just as well. That makes no difference to the light.
- C19 of the second mirror at position 3 is printed as -9.5086 x 10^-4, ten times the value at
  position 2 (-9.5272 x 10^-5). The exponent may be wrong in the text; it stands as printed.
