# Document camera with 6 mirrors that looks at the paper from 40 degrees aside

- lens: US7133217B2/embodiment-1
- source: US7133217B2
- example: embodiment 1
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
from the side, 40 degrees off. Its curved mirrors are shaped so that the picture is a true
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

- Object: a plane, the paper, with its middle at (0, 96.42, -114.91) in the axes of surface 1. It
  is parallel to surface 1. The middle ray runs 150 mm to surface 1 and stands 40 degrees off the
  normal of the paper.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 1.08 mm for
  drawings.
- Fields, object height in mm as (x, y): (0, 0), (0, 112.5), (0, -112.5), (150, 0), (150, 112.5), (150, -112.5).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -84.83 | mirror | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 11.1567364 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.448274 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 11.5702808 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -10.1845579 | mirror | stop, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 12.0841045 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.6670813 | 1.54427 / 70.6 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.185619 | 1.494 / 75 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.5249656 | 1.54427 / 70.6 | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.6747418 | 1.54427 / 70.6 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 0.652993 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0.652993 | 1.51633 | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 1.5326317 | air | surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0502878 | 0.0336416 | 0.024472 | 0.0351971 | 0.0250804 |
| x^0 y^2 | 0.0327718 | 0.0418012 | 0.0187194 | 0.0095308 | 0.0164873 |
| x^2 y^1 | 0.00208525 | 0.00208725 | 8.507400E-05 | 0.00121162 | 1.971300E-04 |
| x^0 y^3 | 9.007150E-04 | -8.770200E-04 | 7.868030E-05 | 6.854900E-04 | 3.233580E-04 |
| x^4 y^0 | 4.927220E-06 | -4.824220E-04 | 1.498540E-05 | 1.711690E-04 | 2.493150E-05 |
| x^2 y^2 | 1.644890E-04 | -9.250660E-05 | 4.966910E-05 | 3.740090E-04 | 3.543430E-05 |
| x^0 y^4 | 6.838610E-05 | 3.361500E-04 | 2.879590E-05 | 1.314640E-04 | -1.243530E-06 |
| x^4 y^1 | 3.125700E-07 | 7.801040E-05 | 7.428500E-07 | 3.691620E-05 | 1.750140E-07 |
| x^2 y^3 | 5.110760E-06 | 2.690550E-04 | 1.944390E-07 | 2.477910E-05 | -4.247390E-07 |
| x^0 y^5 | 3.910630E-06 | -2.317100E-05 | 7.096400E-07 | 4.698530E-06 | -9.250200E-07 |
| x^6 y^0 | 6.046270E-07 | 7.480280E-06 | 3.635670E-08 | 8.983960E-07 | -9.978220E-10 |
| x^4 y^2 | -2.185050E-07 | 2.847970E-05 | 2.762010E-07 | 6.479440E-06 | 1.693990E-07 |
| x^2 y^4 | 1.052590E-07 | -3.759480E-05 | 2.258070E-07 | 4.352170E-06 | 6.144600E-07 |
| x^0 y^6 | 4.329390E-07 | 2.929470E-05 | -1.108450E-07 | 1.390520E-06 | 1.204970E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -71.18 | -16.62 | 0 | 0 | decenter first |
| 4 | 0 | -4.8225546 | -13.85 | 0 | 0 | decenter first |
| 6 | 0 | -7.9381088 | -12.27 | 0 | 0 | decenter first |
| 8 | 0 | -5.381552 | -13.05 | 0 | 0 | decenter first |
| 10 | 0 | -7.9639425 | -11.11 | 0 | 0 | decenter first |
| 12 | 0 | -6.1304909 | 26.9 | 0 | 0 | decenter first |
| 14 | 0 | 0.0015774 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0027429 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.0033401 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -0.0048504 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0.0003449 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0.0003449 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0.0063225 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | object points (0, 112.5) and (0, -112.5) | 1.35 | mm | 0.04 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |
| x1 | half of the picture along x, x of the middle ray | object point (150, 0) | 1.8 | mm | 0.05 | printed | size of the paper, image circle of 4.5 mm in the ratio 4:3 |

## Printed but not compared

- Curves of the lateral aberrations, the distortion and the contrast in figures of the patent.
- Focal lengths and magnifications close to the middle ray. They are for a plane at right angles
  to it, not for the tilted paper.

## Notes

- The distance between surfaces 6 and 7 is printed 11.15, the places give 13.55. The places are
  used, and with them the picture is sharp.
- The distance of the paper is not printed for this embodiment. 150 mm is used. With it the paper
  of 300 x 225 mm just fills the printed image circle of 4.5 mm, and the magnification across is
  0.0120 (the patent prints 0.0122).
- Check: cones of light through the middle of the stop were traced from the middle, the edges and
  two corners of the paper to the image. They meet within 0.017 to 0.053 mm (rms diameter), for an
  entrance pupil of 1.08 mm, the size printed for the other embodiments.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
