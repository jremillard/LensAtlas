# Camera with four mirrors and no lens, F/1.1, 4.95 x 8.2 mm

- lens: US6929373B2/example-4
- source: US6929373B2
- example: Example 4, table 4 in text.md
- type: camera lens, mirrors
- elements: 4
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- f_number: 1.1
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
- Entrance pupil diameter 4.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (10, 0), (10, 10), (10, -10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.7 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -28.27225, x: -105.69323 | -6.7882251 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 39.64773, x: -27.72966 | 15.6906995 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | twisted toroid | y: -43.64144, x: -17.39145 | -17.9059849 | mirror | surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | twisted toroid | y: 20.69433, x: 7.04381 | 6.6683956 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| main curve | x | y | y | x |
| YAD | 1.088440E-04 | -5.604880E-06 | 8.440530E-07 | 1.299510E-04 |
| YAE | 3.065460E-06 | -2.342130E-07 | 5.207570E-08 | -4.203450E-06 |
| YAF |  |  |  | 1.516790E-07 |
| YAG |  |  |  | -1.024770E-09 |
| YAOD | 5.659070E-04 | -6.700240E-05 | 5.004130E-05 | 2.774130E-04 |
| YAOE | -4.124770E-05 | -1.277020E-06 | 6.686260E-07 | 2.063070E-05 |
| YAOF |  |  |  | -3.874490E-07 |
| YAOG |  |  |  | 1.034790E-08 |
| XAD | -1.314960E-04 |  |  | -7.924850E-05 |
| XAE | 7.439030E-07 |  |  | -1.561110E-06 |
| BC | 0.0101233 | 0.00748019 | -9.956600E-04 | -0.0194353 |
| BD | 6.010150E-04 | 2.722240E-04 | -8.005490E-07 | -8.362100E-05 |
| BE | -7.922440E-05 | 6.598060E-07 | -6.108410E-09 | 7.903300E-06 |
| BOC |  | -0.0703043 | -0.00562691 |  |
| BOD |  | -0.00170279 | 4.068880E-05 |  |
| BOE |  | -1.658680E-05 | -1.350450E-09 |  |
| QC | -4.251930E-04 |  |  | -6.608360E-04 |
| QD | 4.345920E-05 |  |  | -6.906830E-06 |
| QE | -1.013850E-06 |  |  | 3.157390E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 4 | 0 | 6.7882251 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 15.6906995 | -7.5 | 0 | 0 | decenter first |
| 8 | 0 | 13.7397455 | 7.5 | 0 | 0 | decenter first |
| 10 | 0 | 3.85 | -46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 4.95 | mm | 0.02 | printed | table 4 |
| fx | focal length in x: image shift divided by the tangent of the angle, small angles | angle in x | 8.2 | mm | 0.05 | printed | table 4 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints a circle of 4.5 mm in front of the first mirror. The F-numbers are
  1.1 in y and 1.82 in x.
- Field: half of it is 10 degrees in y and 10 degrees in x.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve, they are only in the page image. The form here was found by tracing: with it all five
  tables that were taken are sharp, with every sign as printed, and the focal lengths in x and y
  come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.049 to 0.125 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
