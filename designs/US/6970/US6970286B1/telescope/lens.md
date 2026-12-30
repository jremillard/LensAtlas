# US6970286B1: folded telescope of four mirrors with two fields of view

- lens: US6970286B1/telescope
- source: US6970286B1
- example: Tables 1 to 5, in text.md
- type: afocal telescope
- elements: 4
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: mirrors only
- configurations: 2
- object: infinity
- wavelength_um: 4
- reading: AI

## Description

A telescope of four mirrors, one of them flat, for a turret under an airplane. A parallel beam
goes in and a parallel beam 4 times narrower comes out, for a camera behind it. The beam enters
125 mm beside the axis of the first mirror, so no mirror stands in the way. There is an
intermediate image just in front of the flat mirror. A narrow field uses the whole opening, a
wider field only a smaller one.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a list of distances, shifts and tilts from surface to surface. The shifts,
  tilts and distances here were calculated from it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- There is no glass.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 4 um. The main one is 4 um.
- Image plane: none, the light leaves parallel.

| position | d1 | entrance pupil diameter | half field (deg) |
|---|---|---|---|
| 1 | 230 | 203.2 | 0.65 |
| 2 | 321.3581 | 87.2 | 1.335 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | d1 | air | stop, entrance pupil, surface 2 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -599.9988 | -225.5615 | mirror | primary mirror, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -235.7395267 | 169.8597291 | mirror | secondary mirror, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | -161.3566577 | mirror | flat tertiary mirror, surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 406.4280663 | 335.0126188 | mirror | quaternary mirror, surface 7 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | exit pupil, image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.022498 | -1.245090E-11 | 1.162830E-17 | 3.293150E-22 | -2.947410E-27 |
| 5 | -3.958816 | 6.860260E-09 | -2.377160E-13 | 0 | 0 |
| 9 | -0.880195 | -2.448960E-10 | 3.183910E-14 | -3.150740E-18 | 9.829240E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -142.6319 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0.9317 | -0.754 | 0 | 0 | decenter first |
| 6 | 0 | -3.1672268 | 43.754 | 0 | 0 | decenter first |
| 8 | 0 | 171.6159714 | 46.1189 | 0 | 0 | decenter first |
| 10 | 0 | -42.5136404 | -0.1925 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| exit_pupil_1 | diameter of the exit pupil | position 1, middle of the field, x direction | 50.7661 | mm | 0.2 | printed | table 5 |
| exit_pupil_2 | diameter of the exit pupil | position 2, middle of the field, x direction | 21.7846 | mm | 0.09 | printed | table 5 |
| magnification | angular magnification | position 1, small angles | 4 |  | 0.03 | printed | text, "exemplary 4 x reflective telescope" |

## Printed but not compared

- Image quality: not given in the text.

## Notes

- There is no image. The light leaves the telescope parallel within 0.02 mrad, and the last
  surface is the exit pupil, where the main rays of all fields cross. Behind this pupil the camera
  follows.
- Misprint: table 1 prints 318.427 as the radius of the last mirror, table 2 prints its curvature
  as 0.00246046, which is a radius of 406.428 mm. With the curvature the light leaves parallel,
  and the exit pupils of both positions have their printed diameters; so it is the right one.
- The two positions differ only in the entrance pupil: its size and its distance from the first
  mirror. A flat mirror that can be moved in to bypass the telescope is not in the table.
- The sign of the tilts is the one that leads the middle ray to the middle of the exit pupil: it
  arrives there within 0.01 mm. With the other sign it misses it by 66 mm.
- The patent gives no wavelength. The telescope has mirrors only, so the wavelength does not
  matter for the rays; 4 um is taken because the text names an infrared camera.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
