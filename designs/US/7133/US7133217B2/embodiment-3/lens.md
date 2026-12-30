# Document camera with 6 mirrors that looks at the paper from 40 degrees aside, with focusing

- lens: US7133217B2/embodiment-3
- source: US7133217B2
- example: embodiment 3
- type: reproduction lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 2
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a document camera. It stands beside a sheet of paper of 300 x 225 mm and looks at it
from the side, 40 degrees off. Its curved mirrors are shaped so that the picture is a true
rectangle all the same, and sharp everywhere. The first mirror is flat. The other mirrors are the
walls of a solid block. A small lens behind it moves to focus. By Canon, from the patent "Image-
taking optical system and image input apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object: a plane, the paper, with its middle at (0, 102.85, -122.56) in the axes of surface 1. It
  is parallel to surface 1. The middle ray runs 160 mm to surface 1 and stands 40 degrees off the
  normal of the paper.
- Stop: surface 9, an ellipse with the diameter 2.607 along x and 2.068 along y.
- Fields, object height in mm as (x, y): (0, 0), (0, 112.5), (0, -112.5), (150, 0), (150, 112.5), (150, -112.5).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 37, plane.

| position | d17 | d21 | object distance |
|---|---|---|---|
| 1 | 1.5262021 | 5.4429403 | 160 |
| 2 | 1.6762019 | 5.2929405 | 200 |

The lens focuses by moving the small lens behind the stop. The object distance is the way of the middle ray from the paper to surface 1. At 200 the middle of the paper lies at (0, 128.57, -153.20) in the axes of surface 1.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -45.96 | mirror | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -10.7397803 | 1.5588 / 62.55 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 11.168191 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -10.4665772 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 11.5609365 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -10.1679987 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 7.6032561 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.240734 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | d17 | air | stop, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 16.165 | 1.9948128 | 1.48749 / 70.4 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | 14.529 | d21 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0.6747373 | 1.54427 / 70.6 | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 1.1779613 | 1.494 / 75 | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 0.5249683 | 1.54427 / 70.6 | surface 14 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0.6747373 | 1.54427 / 70.6 | surface 15 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 0.6529931 | air | surface 16 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | 0.6529931 | 1.51633 | surface 17 in the patent |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity | 0.7874524 | air | surface 18 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0217847 | 0.0560289 | -0.00430633 | 0.0156114 | 0.0323753 | 0.0238667 | 0.0284156 |
| x^0 y^2 | -0.0400714 | 0.0391912 | 0.0154009 | 0.0143701 | 0.00882536 | 0.0151965 | 0.02691 |
| x^2 y^1 | -8.029290E-04 | 0.00642029 | -0.00225137 | -9.518300E-04 | -9.902130E-04 | -2.899160E-05 | 1.102500E-04 |
| x^0 y^3 | 0.00113588 | 0.00185083 | 0.00270166 | -1.395930E-05 | -2.936980E-05 | -2.531470E-05 | -2.262340E-05 |
| x^4 y^0 | -2.519910E-04 | 1.944170E-05 | -9.597070E-06 | 5.706390E-06 | 1.662180E-04 | 1.854840E-05 | -1.755760E-06 |
| x^2 y^2 | -0.00145846 | 2.336230E-04 | -2.124990E-04 | -1.140820E-05 | 2.487590E-04 | 3.175280E-05 | 2.985210E-05 |
| x^0 y^4 | 1.662960E-04 | 1.708180E-04 | 1.578470E-04 | -1.128260E-06 | 1.456410E-05 | 4.714390E-06 | -7.847000E-05 |
| x^4 y^1 | -3.443560E-05 | -2.254020E-06 | -9.371470E-06 | -1.350110E-06 | -2.061970E-05 | -7.681520E-07 | -1.422990E-05 |
| x^2 y^3 | -1.014200E-04 | -3.222310E-05 | -4.140620E-05 | -2.749180E-06 | -1.856660E-05 | -1.935150E-06 | -2.565120E-05 |
| x^0 y^5 | 2.867380E-04 | 2.528340E-05 | 2.438810E-05 | 3.309330E-07 | 3.573910E-07 | -5.906860E-08 | -6.113790E-06 |
| x^6 y^0 | -1.337530E-06 | -8.451820E-06 | 1.760050E-06 | 9.544800E-08 | 2.113470E-06 | 4.710730E-08 | 2.321850E-06 |
| x^4 y^2 | 1.222310E-05 | -9.220960E-06 | 2.311680E-06 | -2.830000E-08 | 1.899050E-06 | 4.421760E-08 |  |
| x^2 y^4 | -1.368800E-05 | -1.146060E-05 | -5.195820E-06 | -1.380750E-07 | 4.583820E-07 | 7.364220E-08 |  |
| x^0 y^6 | -3.774080E-05 | 2.882350E-06 | 2.505230E-06 | -3.570030E-08 | 1.604830E-08 | 2.230390E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -38.57 | -40 | 0 | 0 | decenter first |
| 4 | 0 | 0.0044354 | 23.3 | 0 | 0 | decenter first |
| 6 | 0 | -4.8122666 | -13.84 | 0 | 0 | decenter first |
| 8 | 0 | -7.9202565 | -12.03 | 0 | 0 | decenter first |
| 10 | 0 | -5.4190449 | -13.02 | 0 | 0 | decenter first |
| 12 | 0 | -7.9829445 | -11.3 | 0 | 0 | decenter first |
| 14 | 0 | -3.8551 | 26.89 | 0 | 0 | decenter first |
| 16 | 0 | 0.0068653 | -0.05 | 0 | 0 | decenter first |
| 18 | 0 | -0.0026698 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -0.004669 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0.0100697 | 0 | 0 | 0 | decenter first |
| 24 | 0 | -0.0054393 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0.002657 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 0.0028819 | 0 | 0 | 0 | decenter first |
| 30 | 0 | -0.0054393 | 0 | 0 | 0 | decenter first |
| 32 | 0 | -0.000225 | 0 | 0 | 0 | decenter first |
| 34 | 0 | -0.000225 | 0 | 0 | 0 | decenter first |
| 36 | 0 | 0.0043229 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | object points (0, 112.5) and (0, -112.5), position 1 | 1.35 | mm | 0.04 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |
| x1 | half of the picture along x, x of the middle ray | object point (150, 0), position 1 | 1.8 | mm | 0.05 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |

## Printed but not compared

- Curves of the lateral aberrations, the distortion and the contrast in figures of the patent.
- Focal lengths and magnifications close to the middle ray. They are for a plane at right angles
  to it, not for the tilted paper.

## Notes

- The distances of surfaces 11 and 18 are printed 8.96 and 0.34, the places give 5.44 and 0.79.
  The places are used, and with them the picture is sharp.
- Check: cones of light through the middle of the stop were traced from the middle, the edges and
  two corners of the paper to the image. They meet within 0.001 to 0.003 mm (rms diameter), with
  light that fills the stop.
- In the second position the rays meet within 0.001 to 0.003 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
