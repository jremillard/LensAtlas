# Projector lens that throws a square picture upwards at 31 degrees without distortion

- lens: US6220712B1/embodiment-2
- source: US6220712B1
- example: Embodiment 2
- type: projection
- elements: 9
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projection lens that stands below the screen and throws the picture upwards at 31 degrees. The
picture is still square and sharp, because all nine lenses are shifted and turned against each
other, each by another amount. The first lens, close to the screen side, is large and thick. The
patent evaluates it backwards, from the screen of 800 x 800 mm to the display of 31 x 28 mm, and
so does this file. By Minolta, from the patent "Oblique projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (XDE, YDE, ZDE) and the tilt ADE of the groups in the axes of its
  surface S1, with the light coming in along Z. It counts tilts counterclockwise. The shifts,
  tilts and distances here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1004.59 from surface 1.
- Stop: surface 13, diameter 10.668.
- Aperture: 10.668 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, -580), (0, -180), (0, -980), (400, -580), (400,
  -180), (400, -980).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -48.6546025 | air | plane parallel to the screen, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 64.705 | 69.8860923 | 1.61 / 60.835 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 178.564 | 18.99715 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | 355.434 | 1.4 | 1.488 / 70.334 | surface 4 in the patent |
| 8 | sphere | 33.755 | 11.5088605 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 654.527 | 6.334 | 1.601 / 37.631 | surface 6 in the patent |
| 11 | even asphere | 49.247 | 39.5366666 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.993967 | air | stop, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -49.899 | 1.4 | 1.587 / 48.492 | surface 9 in the patent |
| 16 | sphere | 133.654 | 2.0597044 | air | surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | 87.253 | 10.378 | 1.721 / 33.907 | surface 11 in the patent |
| 19 | even asphere | -71.804 | 4.278451 | air | surface 12 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | 54.848 | 10 | 1.487 / 70.4 | surface 13 in the patent |
| 22 | sphere | 1163.844 | 8.2673606 | air | surface 14 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | -879.324 | 1.4 | 1.847 / 23.8 | surface 15 in the patent |
| 25 | sphere | 51.448 | 1.6421812 | air | surface 16 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 57.315 | 8.259 | 1.487 / 70.4 | surface 17 in the patent |
| 28 | sphere | -82.859 | 0.8270958 | air | surface 18 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | 60.852 | 10.019 | 1.537 / 65.627 | surface 19 in the patent |
| 31 | even asphere | -105.997 | 65.3629535 | air | surface 20 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.110780E-08 | 1.564400E-10 | -6.626420E-14 | 1.342560E-17 |
| 5 | 0 | 2.227350E-07 | -3.517030E-11 | 4.451490E-15 | -1.818860E-19 |
| 7 | 0 | 4.416710E-06 | -1.666140E-09 | 6.419590E-13 | 9.818580E-17 |
| 11 | 0 | 9.537770E-06 | 9.096860E-09 | -3.167420E-13 | 4.507590E-14 |
| 19 | 0 | 1.330380E-07 | -2.836600E-11 | 4.204480E-15 | 3.784730E-17 |
| 31 | 0 | 2.599500E-06 | -1.493580E-10 | 4.178000E-13 | -1.985710E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -19.7359525 | -19.121147 | 0 | 0 | decenter first |
| 4 | 0 | -46.9864192 | -33.954854 | 0 | 0 | decenter first |
| 6 | 0 | 70.2732403 | 32.241561 | 0 | 0 | decenter first |
| 9 | 0 | -9.858229 | 1.98589 | 0 | 0 | decenter first |
| 12 | 0 | 0.6728156 | -11.15145 | 0 | 0 | decenter first |
| 14 | 0 | -8.582231 | 10.212655 | 0 | 0 | decenter first |
| 17 | 0 | -4.8353481 | -7.799428 | 0 | 0 | decenter first |
| 20 | 0 | 5.3470691 | -2.875096 | 0 | 0 | decenter first |
| 23 | 0 | -10.9184238 | -3.574898 | 0 | 0 | decenter first |
| 26 | 0 | 7.276811 | 9.237271 | 0 | 0 | decenter first |
| 29 | 0 | 4.8560423 | -0.870555 | 0 | 0 | decenter first |
| 32 | 0 | 37.4074171 | 5.648685 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_400_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -580) | 1.019 | deg | 0.06 | printed | TABLE 2 |
| angle_400_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -980) | 14.33 | deg | 0.06 | printed | TABLE 2 |
| angle_400_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -180) | -17.7 | deg | 0.06 | printed | TABLE 2 |
| angle_0_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -980) | 14.42 | deg | 0.06 | printed | TABLE 2 |
| angle_0_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -180) | -17.7 | deg | 0.06 | printed | TABLE 2 |
| angle_0_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -580) | 1.086 | deg | 0.06 | printed | TABLE 2 |
| theta_o | angle between this ray and the normal of the screen | middle of the screen | 31.085 | deg | 0.05 | printed | TABLE 1 |
| theta_i | angle between this ray and the normal of the display | middle of the screen | 0.434 | deg | 0.217 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The middle of the screen lies at y = -580 mm in the axes of surface 1, because the screen is
  tilted by 30 degrees against the plane S1 of the patent. The points of the field are measured
  from the origin of surface 1.
- The patent prints the powers of ten as "10E-6". They mean 10^-6: with 10^-5 the picture is
  blurred by 10 mm and more.
- The patent prints "Eff. Dia." at the stop. It was taken as the diameter.
- Check: light from each of the listed points that fills the stop meets on the image within 0.008
  to 0.017 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
