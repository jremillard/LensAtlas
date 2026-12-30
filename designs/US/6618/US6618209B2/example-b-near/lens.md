# Camera lens with a free-form prism and a mirror that changes shape, near object, example B

- lens: US6618209B2/example-b-near
- source: US6618209B2
- example: example B, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 3.8
- f_number: 2.2
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus. A concave lens stands in front of a free-form prism and a convex
lens behind it. The light leaves the prism to the back, a thin mirror sends it in again, and a
voltage bends this mirror to focus. Two faces of the prism reflect the light inside. This file has
the lens with the mirror for an object at 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and a tilt in the axes of surface 1. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 1.73.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (26, 0), (26, 20), (26, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | 10 | 2.73 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.1536265 | 1.5254 / 56.2 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.422331 | mirror | stop, mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2.0340422 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0.5556724 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -0.6780374 | mirror | mirror that changes its shape, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -3.2232667 | 1.5254 / 56.2 | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -0.4642723 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -17 | -0.8000512 | 1.808 / 40.6 | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | -2.0003951 | air | surface 11 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.04702 | -0.035411 | -0.04702 | -0.063691 | -0.039028 | -0.063691 | -0.04702 |
| x^0 y^2 | -0.018559 | -0.022443 | -0.018559 | -0.052302 | -0.037848 | -0.052302 | -0.018559 |
| x^2 y^1 | -0.0021989 | -4.539600E-04 | -0.0021989 | 0.0020046 | -0.0010212 | 0.0020046 | -0.0021989 |
| x^0 y^3 | -0.0013752 | -6.651700E-04 | -0.0013752 | -0.0014613 | 0.0010709 | -0.0014613 | -0.0013752 |
| x^4 y^0 | 6.301100E-04 | 4.489100E-04 | 6.301100E-04 | -5.978800E-04 | 2.451100E-04 | -5.978800E-04 | 6.301100E-04 |
| x^2 y^2 | -2.353800E-04 | 2.229700E-04 | -2.353800E-04 | -2.544900E-04 | -5.070800E-04 | -2.544900E-04 | -2.353800E-04 |
| x^0 y^4 | -1.287200E-04 | -9.902700E-05 | -1.287200E-04 | 1.521200E-04 | -3.226700E-04 | 1.521200E-04 | -1.287200E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | -3.37 | -12.78 | 0 | 0 | decenter first |
| 5 | 0 | 3.3465046 | -26.55 | 0 | 0 | decenter first |
| 7 | 0 | -2.0309727 | 26.55 | 0 | 0 | decenter first |
| 9 | 0 | -3.1479315 | 26.45 | 0 | 0 | decenter first |
| 11 | 0 | -0.7190467 | 10.56 | 0 | 0 | decenter first |
| 13 | 0 | 0.6050332 | -10.56 | 0 | 0 | decenter first |
| 15 | 0 | 1.9124204 | -26.45 | 0 | 0 | decenter first |
| 17 | 0 | -3.7194423 | 11.76 | 0 | 0 | decenter first |
| 19 | 0 | 0.0042427 | 0 | 0 | 0 | decenter first |
| 21 | 0 | -0.0043908 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.14 | printed | image plane of the table of example B in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 35 um rms in the middle, up to 40 um at the middle of the sides of the picture and
  up to 86 um in its corners, for the full pupil. The rays close to the axis meet +0.104 mm from
  the image plane.
- Calculated focal length 4.070 mm in x and 3.849 mm in y, printed 3.8 mm. The printed one may be
  a mean over the picture.
- Entrance pupil diameter: focal length divided by F-number.
- Two misprints in the coefficients of surface 3 (FFS1) are corrected: C8 is printed -2.1989E-2,
  right is -2.1989E-3; C11 is printed -6.3011E-4, right is +6.3011E-4. Both agree with example D,
  and without them the picture is not sharp at either distance.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-b, example-b-near. They are the same lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
