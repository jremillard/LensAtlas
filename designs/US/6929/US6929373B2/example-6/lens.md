# Camera with four mirrors and no lens, F/2.91, 4.95 x 8.2 mm

- lens: US6929373B2/example-6
- source: US6929373B2
- example: Example 6, table 6 in text.md
- type: camera lens, mirrors
- elements: 4
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

A camera that has only four mirrors, by Matsushita (Panasonic), from the patent "Reflection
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
  normal of each mirror. The drawing shows on which side the light leaves; here the signs of the
  angles were found by tracing, because only one choice is sharp. The shifts, tilts and distances
  were calculated from these numbers.
- Twisted toroid: z = M(u) + S(u, v). u is the direction of the main curve, x or y, and v the
  other one. M(u) = (u²/R1) / (1 + sqrt(1 - (u/R1)²)) + (AD u⁴ + AE u⁶ + AF u⁸ + AG u¹⁰) + (AOD u³
  + AOE u⁵ + AOF u⁷ + AOG u⁹), with R1 the radius in the direction u.
- S(u, v) = (v²/Rs - 2 v sin θ) / (cos θ + sqrt(cos² θ - (v/Rs)² + 2 v sin θ / Rs)) + (AD v⁴ + AE
  v⁶ + AF v⁸ + AG v¹⁰) + (AOD v³ + AOE v⁵ + AOF v⁷ + AOG v⁹). Rs = R2 (1 + BC u² + BD u⁴ + BE u⁶ +
  BF u⁸ + BG u¹⁰ + BOC u + BOD u³ + BOE u⁵ + BOF u⁷ + BOG u⁹), with R2 the radius in the direction
  v. θ = QC u² + QD u⁴ + QE u⁶ in rad.
- The terms of A have the letter of their direction in front: YAD belongs to y⁴, YAOD to y³ and
  XAD to x⁴.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- There is no glass.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 1.75.
- Fields, field angle in deg as (x, y): (0, 0), (0, 25), (0, -25), (5, 0), (5, 25), (5, -25).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.7 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -27.84486, x: -96.60869 | -6.7882251 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 37.58249, x: -27.59662 | 15.5492781 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | twisted toroid | y: -43.41434, x: -17.43582 | -17.8821843 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | twisted toroid | y: 20.65812, x: 7.02149 | 6.6683956 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| main curve | x | y | y | x |
| YAD | 1.035130E-04 | -1.040900E-06 | 7.253320E-07 | 1.192750E-04 |
| YAE | 3.019190E-06 | -1.159600E-07 | 4.582330E-08 | -4.271230E-06 |
| YAF |  |  |  | 1.638430E-07 |
| YAG |  |  |  | -3.476050E-10 |
| YAOD | 7.518340E-04 | -5.896130E-05 | 3.158410E-05 | 2.307920E-04 |
| YAOE | -3.994630E-05 | 1.701060E-07 | 7.170880E-07 | 1.961600E-05 |
| YAOF |  |  |  | -3.532960E-07 |
| YAOG |  |  |  | 1.296390E-08 |
| XAD | 1.825130E-05 |  |  | -9.006980E-05 |
| XAE | -5.810050E-06 |  |  | -1.067080E-06 |
| BC | 0.00273116 | 0.00759351 | -9.774160E-04 | -0.020561 |
| BD | 0.00353144 | 2.696310E-04 | -1.308840E-06 | -1.833240E-04 |
| BE | 8.602750E-05 | 3.410350E-07 | -4.463500E-08 | -9.973230E-06 |
| BOC |  | -0.0678696 | -0.00551823 |  |
| BOD |  | -0.0016985 | 3.979450E-05 |  |
| BOE |  | -1.654080E-05 | 9.757070E-08 |  |
| QC | -6.417360E-04 |  |  | -7.816360E-04 |
| QD | 1.316450E-04 |  |  | -1.090100E-05 |
| QE | 1.206880E-06 |  |  | -1.177530E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 6.7882251 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 15.5492781 | -7.5 | 0 | 0 | decenter first |
| 8 | 0 | 13.7214826 | 7.5 | 0 | 0 | decenter first |
| 10 | 0 | 3.85 | -46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 4.95 | mm | 0.02 | printed | table 6 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints an oval of 1.75 mm in y and 3.0 mm in x. The entrance pupil here is
  the one in y. The F-numbers are 2.91 in y and 2.73 in x.
- Field: half of it is 25 degrees in y and 5 degrees in x.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve, they are only in the page image. The form here was found by tracing: with it all five
  tables that were taken are sharp, with every sign as printed, and the focal lengths in x and y
  come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.010 to 0.038 mm (rms diameter).
- Focal length in x: the patent prints 8.2 mm, as for the examples 3 to 5. Tracing gives 8.38 mm.
  The radius of the first mirror in x differs here, so the printed number was probably carried
  over. It is not used as an expected value.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
