# Camera with two mirrors and no lens, 9.75 x 24.94 mm

- lens: US6929373B2/example-2
- source: US6929373B2
- example: Example 2, table 2 in text.md
- type: camera lens, mirrors
- elements: 2
- surfaces: sphere, twisted toroid, mirror, tilted and decentered
- materials: none, only mirrors
- configurations: 1
- object: infinity
- f_number: 3.25
- wavelength_um: 0.58756
- reading: AI

## Description

A camera that has only two mirrors, by Matsushita (Panasonic), from the patent "Reflection optical
device". The light goes through an open hole, the diaphragm, and is thrown from mirror to mirror
without any mirror standing in its way. The mirrors are twisted toroids, so the picture is sharp
although the light hits them at a slant. The picture is scaled differently in x and y.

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
- Entrance pupil diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (5, 0), (5, 10), (5, -10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.15 | air | stop, diaphragm, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | twisted toroid | y: -15.40531, x: -78.23718 | -15.4931945 | mirror | surface 1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | twisted toroid | y: 14.82636, x: 58.27511 | 13.0077016 | mirror | surface 2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 |
|---|---|---|
| main curve | x | x |
| YAD | -1.111040E-06 | 1.410040E-05 |
| YAE | -7.949400E-06 | -8.100570E-07 |
| YAF | 3.202830E-07 | -1.084310E-08 |
| YAG | 5.580890E-10 | 3.229480E-09 |
| YAOD | 0.00128434 | 2.085560E-04 |
| YAOE | 1.021600E-05 | -3.498590E-06 |
| YAOF | -3.526200E-07 | 9.937880E-08 |
| YAOG | 1.280020E-08 | 3.432380E-09 |
| XAD | 2.971630E-05 | -9.917020E-07 |
| XAE | 2.424030E-06 | 1.653420E-06 |
| BC | -4.084450E-04 | -8.019460E-04 |
| BD | -1.379600E-04 | 3.677920E-05 |
| QC | 1.451930E-04 | 3.074220E-04 |
| QD | -2.896010E-06 | 1.641310E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -30 | 0 | 0 | decenter first |
| 4 | 0 | -8.945 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -7.51 | 53.74 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y: image shift divided by the tangent of the angle, small angles | angle in y | 9.75 | mm | 0.039 | printed | table 2 |
| fx | focal length in x: image shift divided by the tangent of the angle, small angles | angle in x | 24.94 | mm | 0.1 | printed | table 2 |

## Printed but not compared

- Aberration curves: only as figures.

## Notes

- Diaphragm: the patent prints a circle of 3 mm in front of the first mirror. The F-numbers are
  3.25 in y and 8.31 in x.
- Field: half of it is 10 degrees in y and 5 degrees in x.
- Formula: the text of the patent office leaves out the formulas for the main curve and the cross
  curve, they are only in the page image. The form here was found by tracing: with it all five
  tables that were taken are sharp, with every sign as printed, and the focal lengths in x and y
  come out as printed.
- Check: rays were traced from the diaphragm to the image for all fields, with the full diaphragm.
  They meet within 0.019 to 0.038 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
