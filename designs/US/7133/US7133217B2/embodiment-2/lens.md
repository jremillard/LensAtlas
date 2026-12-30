# Document camera with 6 mirrors that looks at the paper from 60 degrees aside

- lens: US7133217B2/embodiment-2
- source: US7133217B2
- example: embodiment 2
- type: reproduction lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens for a document camera. It stands beside a sheet of paper of 300 x 225 mm and looks at it
from the side, 60 degrees off. Its curved mirrors are shaped so that the picture is a true
rectangle all the same, and sharp everywhere. The first mirror is flat. All mirrors are in air.
Plates in front of the sensor are the only glass. By Canon, from the patent "Image-taking optical
system and image input apparatus".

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

- Object: a plane, the paper, with its middle at (0, 76.07, -163.14) in the axes of surface 1. Its
  z axis is turned by 35.00 degrees from the z axis of surface 1 towards +y. The middle ray runs
  180 mm to surface 1 and stands 60 degrees off the normal of the paper.
- Stop: surface 7, an ellipse with the diameter 2.670 along x and 1.320 along y.
- Fields, object height in mm as (x, y): (0, 0), (0, 112.5), (0, -112.5), (150, 0), (150, 112.5), (150, -112.5).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -73.17 | mirror | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 12.5318828 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.4466742 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.5521163 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -10.1651808 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 7.605695 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 11.2650654 | air | stop, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0.6711801 | 1.54427 / 70.6 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 1.1810586 | 1.494 / 75 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.5189408 | 1.54427 / 70.6 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.6711801 | 1.54427 / 70.6 | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0.6621178 | air | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 0.6530555 | 1.51633 | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 0.3219966 | air | surface 14 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0454164 | 0.0177684 | 0.0204974 | 0.0415932 | 0.0245279 |
| x^0 y^2 | 0.0200093 | 0.0311228 | 0.0118076 | 0.0127608 | 0.0183302 |
| x^2 y^1 | 0.00162184 | -3.038580E-05 | -5.426770E-04 | 1.442070E-04 | 6.694230E-05 |
| x^0 y^3 | 1.453740E-04 | -0.00428789 | -9.259100E-04 | -1.744250E-05 | 3.299240E-06 |
| x^4 y^0 | -6.581350E-05 | -1.604770E-04 | 1.787870E-05 | 3.030010E-04 | 2.032660E-05 |
| x^2 y^2 | 1.058340E-04 | -1.575180E-05 | 1.844910E-05 | 3.008920E-04 | 2.643290E-05 |
| x^0 y^4 | 2.412900E-05 | 4.817940E-04 | -2.422660E-05 | 9.444400E-05 | 1.260120E-05 |
| x^4 y^1 | -2.763530E-06 | 1.239760E-05 | -5.225500E-07 | -1.014110E-05 | -4.086030E-07 |
| x^2 y^3 | 4.296900E-06 | 1.443300E-05 | -1.653040E-06 | -2.870330E-05 | -1.450940E-06 |
| x^0 y^5 | 5.409900E-07 | -1.565910E-05 | 1.245400E-06 | -1.329510E-06 | -1.582750E-07 |
| x^6 y^0 | 1.251800E-06 | -6.020540E-07 | -3.300200E-08 | 1.324440E-06 | 3.745440E-08 |
| x^4 y^2 | -4.928630E-08 | -3.686450E-06 | -1.059880E-09 | 7.653760E-06 | 2.158170E-07 |
| x^2 y^4 | 2.325540E-07 | -2.660130E-07 | 7.765160E-09 | 6.908520E-06 | 2.429760E-07 |
| x^0 y^6 | 1.781600E-08 | -1.958730E-06 | 1.972410E-07 | 6.316320E-07 | 1.154760E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -34.12 | -1.62 | 0 | 0 | decenter first |
| 4 | 0 | -5.4164483 | -13.85 | 0 | 0 | decenter first |
| 6 | 0 | -7.9412278 | -12.1 | 0 | 0 | decenter first |
| 8 | 0 | -5.4224266 | -13.03 | 0 | 0 | decenter first |
| 10 | 0 | -7.9876091 | -11.28 | 0 | 0 | decenter first |
| 12 | 0 | -3.8449842 | 26.88 | 0 | 0 | decenter first |
| 14 | 0 | -0.0009074 | -0.01 | 0 | 0 | decenter first |
| 16 | 0 | -0.0041481 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.0007462 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 0.0006666 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.0041481 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0.0000797 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0.0043074 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 0.0042676 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | object points (0, 112.5) and (0, -112.5) | 1.35 | mm | 0.047 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |
| x1 | half of the picture along x, x of the middle ray | object point (150, 0) | 1.8 | mm | 0.05 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |

## Printed but not compared

- Curves of the lateral aberrations, the distortion and the contrast in figures of the patent.
- Focal lengths and magnifications close to the middle ray. They are for a plane at right angles
  to it, not for the tilted paper.

## Notes

- The distances D1 and D2 are printed 70.00 and 24.39, the places give 80.73 and 13.65. The places
  are used, and with them the picture is sharp.
- The distance of the paper is not printed for this embodiment. 180 mm is used. With it the paper
  of 300 x 225 mm just fills the printed image circle of 4.5 mm, and the magnification across is
  0.0120 (the patent prints 0.0122).
- Check: cones of light through the middle of the stop were traced from the middle, the edges and
  two corners of the paper to the image. They meet within 0.001 to 0.011 mm (rms diameter), with
  light that fills the stop.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
