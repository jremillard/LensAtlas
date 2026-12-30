# Camera with four mirrors and no lens, 4.95 x 8.2 mm, table 12

- lens: US6896382B2/table-12
- source: US6896382B2
- example: Table 12 in text.md
- type: camera lens, mirrors
- elements: 4
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- f_number: 1.65
- half_field_deg: 7.1
- wavelength_um: 0.58756
- reading: AI

## Description

A camera that has only four mirrors, by Matsushita (Panasonic), from the patent "Reflective
optical device". The light goes through an open hole, the diaphragm, and is thrown from mirror to
mirror without any mirror standing in its way. Such a camera works for infrared light too, because
the light never passes through a material. The mirrors are twisted toroids, so the picture is
sharp although the light hits them at a slant. The picture is scaled differently in x and y.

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
- Entrance pupil diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5), (0, -5), (5, 0), (5, 5), (5, -5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4.61 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -26.0586, x: -231.38724 | -7.61554 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 47.1436, x: -14.091 | 14.0360696 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | twisted toroid | y: -48.71404, x: -20.18595 | -25.3873069 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | twisted toroid | y: 19.60674, x: 8.10187 | 6.6424148 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| main curve | x | y | y | x |
| YAD | 1.130860E-04 | -1.058550E-05 | -3.390480E-06 | 1.245010E-04 |
| YAE | 3.511770E-06 | 5.154190E-08 | -3.939600E-10 | -4.206980E-06 |
| YAF |  |  |  | 1.532400E-07 |
| YAG |  |  |  | -1.576610E-09 |
| YAOD | 6.951090E-04 | -1.618590E-04 | 3.510270E-05 | 2.997000E-04 |
| YAOE | -3.688960E-05 | -3.577010E-07 | 6.872390E-07 | 1.980460E-05 |
| YAOF |  |  |  | -4.449080E-07 |
| YAOG |  |  |  | 6.019270E-09 |
| XAD | -8.996030E-04 |  |  | 4.360660E-04 |
| XAE | 5.892300E-05 |  |  | -1.343090E-05 |
| BC | -0.0280934 | 0.00886211 | -7.233840E-04 | -0.0184671 |
| BD | 0.00515443 | 2.792290E-04 | 1.686860E-06 | 5.844170E-04 |
| BE | -3.444500E-04 | -1.517490E-07 | -2.026860E-08 | -3.576620E-05 |
| BOC |  | -0.0851733 | -0.00128481 |  |
| BOD |  | -0.00133082 | 1.875480E-05 |  |
| BOE |  | -1.671580E-05 | 7.685480E-09 |  |
| QC | -7.074680E-04 |  |  | -1.675130E-04 |
| QD | 1.314880E-04 |  |  | -4.573920E-05 |
| QE | -1.054270E-06 |  |  | 1.839920E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 7.61554 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 14.0360696 | -7.5 | 0 | 0 | decenter first |
| 8 | 0 | 19.4803657 | 7.5 | 0 | 0 | decenter first |
| 10 | 0 | 3.835 | -46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 4.95 | mm | 0.03 | printed | table 12 |
| fx | focal length in x: image shift divided by the tangent of the angle, small angles | angle in x | 8.2 | mm | 0.05 | printed | table 12 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints a circle of 3 mm. The F-numbers are 1.65 in y and 2.73 in x.
- Field: the patent does not print it with the table. 5 degrees to each side is a choice for the
  check. Two sister lenses in US6929373B2 (examples 3 and 5) print 5 to 20 degrees.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve. The form is the one found for the sister patent US6929373B2; with it the focal lengths in
  x and y come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.038 to 0.067 mm (rms radius).
- The side to which each mirror turns the light is only in the drawing. Here it zigzags as in the
  sister patent, the choice that is sharpest or as sharp as any.
- The same table stands in US6908200B1.
- XAE of the first mirror is missing in the text of this patent; 5.8923E-05 is taken from the same
  table in US6908200B1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
