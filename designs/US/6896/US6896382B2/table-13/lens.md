# Camera with four mirrors and no lens, 4.95 x 4.95 mm, table 13

- lens: US6896382B2/table-13
- source: US6896382B2
- example: Table 13 in text.md
- type: camera lens, mirrors
- elements: 4
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- f_number: 1.55
- half_field_deg: 7.1
- wavelength_um: 0.58756
- reading: AI

## Description

A camera that has only four mirrors, by Matsushita (Panasonic), from the patent "Reflective
optical device". The light goes through an open hole, the diaphragm, and is thrown from mirror to
mirror without any mirror standing in its way. Such a camera works for infrared light too, because
the light never passes through a material. The mirrors are twisted toroids, so the picture is
sharp although the light hits them at a slant.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distances along the middle ray and the angle between the middle ray and the
  normal of each mirror. The shifts, tilts and distances were calculated from these numbers.
- Twisted toroid: z = M(u) + S(u, v). u is the direction of the main curve, x or y, and v the
  other one. M(u) = (u²/R1) / (1 + sqrt(1 - (u/R1)²)) + (AD u⁴ + AE u⁶ + AF u⁸ + AG u¹⁰) + (AOD u³
  + AOE u⁵ + AOF u⁷ + AOG u⁹), with R1 the radius in the direction u.
- S(u, v) = (v²/Rs - 2 v sin θ) / (cos θ + sqrt(cos² θ - (v/Rs)² + 2 v sin θ / Rs)) + (AD v⁴ + AE
  v⁶ + AF v⁸ + AG v¹⁰). Rs = R2 (1 + BC u² + BD u⁴ + BE u⁶ + BF u⁸ + BG u¹⁰ + BOC u + BOD u³ + BOE
  u⁵ + BOF u⁷ + BOG u⁹), with R2 the radius in the direction v. θ = QC u² + QD u⁴ + QE u⁶ in rad.
- The terms of A have the letter of their direction in front: YAD belongs to y⁴, YAOD to y³ and
  XAD to x⁴.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- There is no glass.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5), (0, -5), (5, 0), (5, 5), (5, -5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -56.05448, x: -216.244 | -6.1447579 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 43.65798, x: -38.709 | 15.853334 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | twisted toroid | y: -37.19418, x: -15.512 | -16.6487189 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | twisted toroid | y: 13.61471, x: 6.689 | 5.5230291 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| main curve | x | y | y | y |
| YAD |  | 7.839000E-06 | 3.466700E-06 | 8.970600E-05 |
| YAE |  |  | -9.739200E-09 | 3.893700E-06 |
| YAF |  |  |  | -1.797200E-07 |
| YAG |  |  |  | 4.622600E-09 |
| YAOD |  | 1.488600E-04 | 6.023000E-05 | 6.286700E-04 |
| YAOE |  |  | 1.188300E-07 | 1.825200E-05 |
| YAOF |  |  |  | 3.051600E-07 |
| YAOG |  |  |  | -8.609700E-09 |
| BC | -2.896900E-04 | 0.019375 | -0.0011697 | -0.0076081 |
| BD |  | -7.256300E-06 | -5.584800E-06 | -2.027900E-05 |
| BE |  |  | 3.108900E-08 | 2.087100E-06 |
| BF |  |  |  | -5.332000E-08 |
| BOC |  | -0.14554 | -0.013653 | -0.010168 |
| BOD |  | -0.0023041 | 5.676800E-06 | -3.302100E-04 |
| BOE |  | 1.464600E-05 | 7.058100E-07 | 9.932000E-06 |
| BOF |  |  |  | -1.912900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 6.1447579 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 15.853334 | -6.75 | 0 | 0 | decenter first |
| 8 | 0 | 13.1247917 | 15.25 | 0 | 0 | decenter first |
| 10 | 0 | 2.3443868 | -25.7 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 4.95 | mm | 0.03 | printed | table 13 |
| fx | focal length in x: image shift divided by the tangent of the angle, small angles | angle in x | 4.95 | mm | 0.05 | printed | table 13 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints a circle of 3.2 mm. The F-numbers are 1.55 in y and 1.55 in x.
- Field: the patent does not print it with the table. 5 degrees to each side is a choice for the
  check. Two sister lenses in US6929373B2 (examples 3 and 5) print 5 to 20 degrees.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve. The form is the one found for the sister patent US6929373B2; with it the focal lengths in
  x and y come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.018 to 0.023 mm (rms radius).
- The side to which each mirror turns the light is only in the drawing. Here it zigzags as in the
  sister patent, the choice that is sharpest or as sharp as any.
- The same table stands in US6908200B1.
- BOC of the second mirror: the text of this patent prints -1.4554 x 10^-6, the same table in
  US6908200B1 -0.14554. With the second value the light is sharp, with the first it is not.
- The table prints "rds" for the radius in y of the first mirror.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
