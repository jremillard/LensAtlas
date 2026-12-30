# Camera with four mirrors and no lens, F/0.95, 4.95 x 8.2 mm

- lens: US6929373B2/example-3
- source: US6929373B2
- example: Example 3, table 3 in text.md
- type: camera lens, mirrors
- elements: 4
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- f_number: 0.95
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
- Entrance pupil diameter 5.2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 5), (0, -5), (5, 0), (5, 5), (5, -5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.7 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -28.27521, x: -105.98079 | -6.7882251 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 41.39209, x: -27.71945 | 15.6765573 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | twisted toroid | y: -43.65138, x: -17.39224 | -17.9059849 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | twisted toroid | y: 20.69789, x: 7.04215 | 6.6683956 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| main curve | x | y | y | x |
| YAD | 1.025560E-04 | -7.167420E-05 | 1.178560E-06 | 1.260720E-04 |
| YAE | 2.830970E-06 | -3.459710E-08 | 4.888590E-08 | -4.271730E-06 |
| YAF |  |  |  | 1.516520E-07 |
| YAG |  |  |  | -9.765240E-10 |
| YAOD | 5.069720E-04 | -1.521260E-04 | 5.536000E-05 | 2.612730E-04 |
| YAOE | -3.750500E-05 | -2.228630E-06 | 4.281080E-07 | 2.136180E-05 |
| YAOF |  |  |  | -3.792310E-07 |
| YAOG |  |  |  | 1.033120E-08 |
| XAD | -1.096200E-04 |  |  | -7.442210E-05 |
| XAE | 3.231600E-06 |  |  | -5.767850E-07 |
| BC | 0.0129266 | 0.00778348 | -0.00100083 | -0.0184455 |
| BD | 6.310680E-04 | 6.350200E-04 | -4.035990E-07 | -1.680890E-05 |
| BE | -1.121130E-04 | 1.398080E-04 | -9.686100E-09 | 1.098030E-05 |
| BOC |  | -0.0732163 | -0.00554207 |  |
| BOD |  | -0.00244275 | 2.488960E-05 |  |
| BOE |  | -3.239710E-04 | -3.600090E-07 |  |
| QC | -5.704420E-04 |  |  | -7.052600E-04 |
| QD | 2.940190E-05 |  |  | -7.441360E-06 |
| QE | -1.832850E-06 |  |  | 6.105700E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 6.7882251 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 15.6765573 | -7.5 | 0 | 0 | decenter first |
| 8 | 0 | 13.7397455 | 7.5 | 0 | 0 | decenter first |
| 10 | 0 | 3.85 | -46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 4.95 | mm | 0.02 | printed | table 3 |
| fx | focal length in x: image shift divided by the tangent of the angle, small angles | angle in x | 8.2 | mm | 0.05 | printed | table 3 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints a circle of 5.2 mm in front of the first mirror. The F-numbers are
  0.95 in y and 1.58 in x.
- Field: half of it is 5 degrees in y and 5 degrees in x.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve, they are only in the page image. The form here was found by tracing: with it all five
  tables that were taken are sharp, with every sign as printed, and the focal lengths in x and y
  come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.061 to 0.108 mm (rms diameter).
- Table 3: the patent prints one term of the third mirror as BO. It stands in the place of BD, so
  BD is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
