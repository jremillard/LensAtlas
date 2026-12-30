# Projector lens that throws a square picture upwards at 31 degrees without distortion

- lens: US6220712B1/embodiment-1
- source: US6220712B1
- example: Embodiment 1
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹² + A14 r¹⁴, with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1004.59 from surface 1.
- Stop: surface 13, diameter 12.366.
- Aperture: 12.366 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, -580), (0, -180), (0, -980), (400, -580), (400,
  -180), (400, -980).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -17.1257485 | air | plane parallel to the screen, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 69.134 | 22.937218 | 1.61 / 60.842 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 112.86 | 51.0111328 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -914.414 | 4.919 | 1.487 / 70.4 | surface 4 in the patent |
| 8 | sphere | 44.553 | 24.2321269 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | 77.058 | 2.4 | 1.666 / 33.807 | surface 6 in the patent |
| 11 | even asphere | 39.055 | 38.6009541 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -2.183735 | air | stop, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -566.242 | 2.4 | 1.789 / 33.878 | surface 9 in the patent |
| 16 | sphere | 208.397 | 2.4367533 | air | surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | 73.058 | 7.054 | 1.847 / 23.8 | surface 11 in the patent |
| 19 | even asphere | -127.255 | 10.5446132 | air | surface 12 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | 123.395 | 10 | 1.527 / 66.442 | surface 13 in the patent |
| 22 | sphere | -42.117 | 1.0850728 | air | surface 14 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | -40.37 | 2.4 | 1.827 / 24.338 | surface 15 in the patent |
| 25 | sphere | 61.122 | 2.1481282 | air | surface 16 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | 90.48 | 6.867 | 1.62 / 60.3 | surface 17 in the patent |
| 28 | sphere | -86.245 | 1.1230791 | air | surface 18 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | 241.77 | 7.653 | 1.62 / 60.3 | surface 19 in the patent |
| 31 | even asphere | -57.394 | 58.8211254 | air | surface 20 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.557340E-07 | -5.276560E-10 | 3.743530E-13 | -1.493790E-16 | 2.896320E-20 | -2.364180E-24 |
| 5 | 0 | -1.711160E-08 | 2.397560E-11 | -5.987820E-15 | 3.877660E-19 | 2.029130E-24 | -1.039580E-27 |
| 7 | 0 | 3.185390E-06 | -9.007230E-10 | 2.077620E-13 | -4.383540E-18 | 0 | 0 |
| 11 | 0 | 5.261690E-06 | 1.337730E-08 | -2.967410E-11 | 5.393520E-14 | 0 | 0 |
| 19 | 0 | -5.725560E-08 | -1.158050E-10 | -1.119230E-13 | 1.140180E-15 | 0 | 0 |
| 31 | 0 | 1.708600E-06 | -2.032680E-10 | -2.427680E-13 | -4.082410E-17 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -28.3706634 | -53.59247 | 0 | 0 | decenter first |
| 4 | 0 | -63.0478052 | -23.29076 | 0 | 0 | decenter first |
| 6 | 0 | 89.6910584 | 57.268084 | 0 | 0 | decenter first |
| 9 | 0 | -10.2512136 | 17.090712 | 0 | 0 | decenter first |
| 12 | 0 | 0.3611788 | -27.475566 | 0 | 0 | decenter first |
| 14 | 0 | -21.79147 | 16.978165 | 0 | 0 | decenter first |
| 17 | 0 | 16.1851268 | -4.703388 | 0 | 0 | decenter first |
| 20 | 0 | 0.081863 | -1.085146 | 0 | 0 | decenter first |
| 23 | 0 | -0.7611676 | 1.184741 | 0 | 0 | decenter first |
| 26 | 0 | 4.5960103 | 6.722999 | 0 | 0 | decenter first |
| 29 | 0 | -1.2237796 | -4.357593 | 0 | 0 | decenter first |
| 32 | 0 | 40.6678315 | -4.171088 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_400_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -580) | 0.896 | deg | 0.06 | printed | TABLE 2 |
| angle_400_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -980) | 14.39 | deg | 0.06 | printed | TABLE 2 |
| angle_400_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (400, -180) | -18.1 | deg | 0.06 | printed | TABLE 2 |
| angle_0_m400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -980) | 14.44 | deg | 0.06 | printed | TABLE 2 |
| angle_0_400 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -180) | -18.0 | deg | 0.101 | printed | TABLE 2 |
| angle_0_0 | angle of the ray to the middle of the stop, in the plane of symmetry of the lens, from the normal of the plane S1 of the patent (30 deg from the normal of the screen) | object point (0, -580) | 0.943 | deg | 0.06 | printed | TABLE 2 |
| theta_o | angle between this ray and the normal of the screen | middle of the screen | 30.943 | deg | 0.05 | printed | TABLE 1 |
| theta_i | angle between this ray and the normal of the display | middle of the screen | 2.434 | deg | 0.132 | printed | TABLE 1 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The middle of the screen lies at y = -580 mm in the axes of surface 1, because the screen is
  tilted by 30 degrees against the plane S1 of the patent. The points of the field are measured
  from the origin of surface 1.
- The patent prints the powers of ten as "10E-6". They mean 10^-6: with 10^-5 the picture is
  blurred by 10 mm and more.
- The patent prints "Eff. Dia." at the stop. It was taken as the diameter.
- Check: light from each of the listed points that fills the stop meets on the image within 0.006
  to 0.019 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
