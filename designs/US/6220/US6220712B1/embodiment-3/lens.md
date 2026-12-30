# Projector lens that throws a square picture upwards at 31 degrees without distortion

- lens: US6220712B1/embodiment-3
- source: US6220712B1
- example: Embodiment 3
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
- Stop: surface 12, diameter 8.765.
- Aperture: 8.765 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, -580), (0, -180), (0, -980), (400, -580), (400,
  -180), (400, -980).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -22.3570993 | air | plane parallel to the screen, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | 59.725 | 31.796 | 1.738 / 50.656 | surface 2 in the patent |
| 4 | sphere | 62.738 | 27.7805974 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | even asphere | 167.959 | 2.5 | 1.487 / 70.4 | surface 4 in the patent |
| 7 | sphere | 41.689 | 17.1486844 | air | surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 89.416 | 2.5 | 1.614 / 36.037 | surface 6 in the patent |
| 10 | even asphere | 49.188 | 20.9943725 | air | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 1.046071 | air | stop, surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -26.002 | 3.758 | 1.62 / 60.3 | surface 9 in the patent |
| 15 | sphere | -355.801 | 4.833679 | air | surface 10 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 155.4 | 15.452 | 1.612 / 60.711 | surface 11 in the patent |
| 18 | even asphere | -47.997 | 2.5779811 | air | surface 12 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | 69.49 | 10 | 1.487 / 70.4 | surface 13 in the patent |
| 21 | sphere | 897.565 | 14.2440899 | air | surface 14 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | -161.271 | 2.5 | 1.847 / 23.8 | surface 15 in the patent |
| 24 | sphere | 97.141 | 2.0093658 | air | surface 16 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | 85.52 | 12.999 | 1.654 / 56.777 | surface 17 in the patent |
| 27 | sphere | -80.068 | 0.9958344 | air | surface 18 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | 96.557 | 9.538 | 1.62 / 60.3 | surface 19 in the patent |
| 30 | even asphere | -103.948 | 61.6348435 | air | surface 20 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.278610E-06 | 5.866720E-10 | -1.042730E-12 | 6.436370E-16 |
| 10 | 0 | 9.029970E-06 | -8.782770E-09 | 7.177990E-11 | -8.337370E-14 |
| 18 | 0 | 5.505850E-07 | -3.703620E-10 | 4.553520E-13 | -1.754670E-16 |
| 30 | 0 | 2.368000E-06 | -2.516900E-10 | 3.414360E-13 | 4.467260E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -36.0018881 | -44.945406 | 0 | 0 | decenter first |
| 5 | 0 | 25.4978222 | 24.8192 | 0 | 0 | decenter first |
| 8 | 0 | -10.373121 | -1.399484 | 0 | 0 | decenter first |
| 11 | 0 | -2.9814813 | -8.47431 | 0 | 0 | decenter first |
| 13 | 0 | -8.51493 | 20 | 0 | 0 | decenter first |
| 16 | 0 | -6.0298768 | -15.604623 | 0 | 0 | decenter first |
| 19 | 0 | 23.1690387 | 15.604623 | 0 | 0 | decenter first |
| 22 | 0 | -17.3540257 | -21.996363 | 0 | 0 | decenter first |
| 25 | 0 | 7.5149668 | 8.890728 | 0 | 0 | decenter first |
| 28 | 0 | 0.4956386 | 0.725582 | 0 | 0 | decenter first |
| 31 | 0 | 19.2930438 | 1.872424 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_400_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -580) | 0.879 | deg | 0.06 | printed | TABLE 2 |
| angle_400_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -980) | 14.0 | deg | 0.06 | printed | TABLE 2 |
| angle_400_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -180) | -17.5 | deg | 0.13 | printed | TABLE 2 |
| angle_0_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -980) | 14.05 | deg | 0.06 | printed | TABLE 2 |
| angle_0_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -180) | -17.5 | deg | 0.06 | printed | TABLE 2 |
| angle_0_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -580) | 0.953 | deg | 0.06 | printed | TABLE 2 |
| theta_o | angle between this ray and the normal of the screen | middle of the screen | 30.952 | deg | 0.05 | printed | TABLE 1 |
| theta_i | angle between this ray and the normal of the display | middle of the screen | 0.847 | deg | 0.214 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The middle of the screen lies at y = -580 mm in the axes of surface 1, because the screen is
  tilted by 30 degrees against the plane S1 of the patent. The points of the field are measured
  from the origin of surface 1.
- The patent prints the powers of ten as "10E-6". They mean 10^-6: with 10^-5 the picture is
  blurred by 10 mm and more.
- The patent prints "Eff. Dia." at the stop. It was taken as the diameter.
- Check: light from each of the listed points that fills the stop meets on the image within 0.009
  to 0.022 mm (rms diameter). At the edge up to 10 of 29 traced rays are lost.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
