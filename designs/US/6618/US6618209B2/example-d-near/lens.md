# Camera lens with a free-form prism and a mirror that changes shape, two powered elements, near object, example D

- lens: US6618209B2/example-d-near
- source: US6618209B2
- example: example D, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 4.2
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A small wide-angle camera lens by Olympus with only one concave lens and one free-form prism. The
light leaves the prism to the back, a thin mirror sends it in again, and a voltage bends this
mirror to focus. Two faces of the prism reflect the light inside. This file has the lens with the
mirror for an object at 100 mm.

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
- Stop: surface 7.
- Entrance pupil diameter 1.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.2), (0, -20.2), (26.1, 0), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.5168 / 64.1 | surface 1 in the patent |
| 2 | sphere | 10 | 3.7 | air | surface 2 in the patent |
| 3 | sphere | infinity | -0.97 | air | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.1536265 | 1.5254 / 56.2 | surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.422331 | mirror | stop, mirror inside the prism, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.0340422 | mirror | mirror inside the prism, surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0.5462192 | air | surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -0.6616214 | mirror | mirror that changes its shape, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -3.2232667 | 1.5254 / 56.2 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -1.0591606 | air | surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -0.5500909 | 1.5163 / 64.1 | surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -2.0003951 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.047148 | -0.035411 | -0.047148 | -0.063691 | -0.036403 | -0.063691 | -0.047148 |
| x^0 y^2 | -0.018559 | -0.022443 | -0.018559 | -0.052302 | -0.035596 | -0.052302 | -0.018559 |
| x^2 y^1 | -0.0021989 | -4.539600E-04 | -0.0021989 | 0.0020046 | -9.327600E-04 | 0.0020046 | -0.0021989 |
| x^0 y^3 | -0.0013752 | -6.651700E-04 | -0.0013752 | -0.0014613 | 0.0010425 | -0.0014613 | -0.0013752 |
| x^4 y^0 | 6.301100E-04 | 4.489100E-04 | 6.301100E-04 | -5.978800E-04 | 1.714200E-04 | -5.978800E-04 | 6.301100E-04 |
| x^2 y^2 | -2.353800E-04 | 2.229700E-04 | -2.353800E-04 | 2.544900E-04 | -6.275600E-04 | 2.544900E-04 | -2.353800E-04 |
| x^0 y^4 | -1.287200E-04 | -9.902700E-05 | -1.287200E-04 | 1.521200E-04 | -3.767500E-04 | 1.521200E-04 | -1.287200E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.37 | -12.78 | 0 | 0 | decenter first |
| 6 | 0 | 3.3465046 | -26.55 | 0 | 0 | decenter first |
| 8 | 0 | -2.0309727 | 26.55 | 0 | 0 | decenter first |
| 10 | 0 | -3.1479315 | 26.45 | 0 | 0 | decenter first |
| 12 | 0 | -0.6801798 | 10.56 | 0 | 0 | decenter first |
| 14 | 0 | 0.568557 | -10.56 | 0 | 0 | decenter first |
| 16 | 0 | 1.9124204 | -26.45 | 0 | 0 | decenter first |
| 18 | 0 | -3.5845054 | 11.76 | 0 | 0 | decenter first |
| 20 | 0 | -0.0002076 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.0043908 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.17 | printed | image plane of the table of example D in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 29 um rms in the middle, up to 44 um at the middle of the sides of the picture and
  up to 51 um in its corners, for the full pupil. The rays close to the axis meet +0.127 mm from
  the image plane.
- Calculated focal length 4.728 mm in x and 4.463 mm in y, printed 4.2 mm. The printed one may be
  a mean over the picture.
- Entrance pupil diameter: focal length divided by F-number.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-d, example-d-near. They are the same lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
