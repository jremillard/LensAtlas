# Stereo endoscope objective, 18 elements, 0.5893 mm

- lens: US11933961B2/example-5
- source: US11933961B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 18
- surfaces: sphere, decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.5893
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective, one of two channels from the patent "Stereoscopic vision endoscope
objective optical system and endoscope using the same" by OLYMPUS CORPORATION. It has 18 lens
elements. The front group is an afocal attachment in common for both eyes. Behind it the axis moves
sideways by half the distance of the two rear groups. One lens moves to focus from the far to the
near object. A test of shifted lens groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Aperture: 0.8 mm diameter at the stop.
- Field: image heights up to 0.45.
- Image: surface 35, plane.

| position | object distance | d20 | d23 |
|---|---|---|---|
| 1 | 10 | 0.11969 | 0.53031 |
| 2 | 2 | 0.465 | 0.185 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3 | 1.88300/40.76 |  |
| 2 | sphere | 5.0431 | 0.43 | air |  |
| 3 | sphere | -4.6915 | 0.3 | 1.74100/52.64 |  |
| 4 | sphere | 4.9455 | 0.61 | 1.92286/18.90 |  |
| 5 | sphere | 130.4245 | 0.38 | air |  |
| 6 | sphere | -1.8638 | 0.3 | 1.48749/70.23 |  |
| 7 | sphere | 2.3779 | 0.4105 | air |  |
| 8 | sphere | 4.3309 | 0.73 | 1.69680/55.53 |  |
| 9 | sphere | -3.8769 | 0.1 | air |  |
| 10 | sphere | 33.926 | 0.3 | 1.85026/32.27 |  |
| 11 | sphere | 3.3817 | 0.95 | 1.49700/81.54 |  |
| 12 | sphere | -2.6859 | 0.12 | air |  |
| 13 | coordinate break |  | 0 |  | axis of one rear group |
| 14 | sphere | -1.3145 | 0.21 | 2.00330/28.27 |  |
| 15 | sphere | 0.6756 | 0.41 | 1.51633/64.14 |  |
| 16 | sphere | -1.8029 | 0.1 | air |  |
| 17 | sphere | infinity | 0.24 | 1.84666/23.78 |  |
| 18 | sphere | 7.9287 | 0.49 | 1.80610/40.92 |  |
| 19 | sphere | -1.1 | 0.05 | air |  |
| 20 | sphere | infinity | d20 | air | stop |
| 21 | sphere | infinity | 0.32 | 1.49700/81.54 |  |
| 22 | sphere | 1.1309 | 0.33 | 1.84666/23.78 |  |
| 23 | sphere | 1.2208 | d23 | air |  |
| 24 | sphere | 1.7338 | 0.7 | 1.48749/70.23 |  |
| 25 | sphere | -7.4321 | 0.1 | air |  |
| 26 | sphere | 1.8975 | 0.6 | 1.49700/81.54 |  |
| 27 | sphere | infinity | 0.13 | air |  |
| 28 | sphere | 1.2646 | 0.51 | 1.51633/64.14 |  |
| 29 | sphere | 9.4761 | 0.3 | 1.95906/17.47 |  |
| 30 | sphere | 0.7 | 0.34 | air |  |
| 31 | sphere | 3.1035 | 0.45 | 1.51633/64.14 |  |
| 32 | sphere | infinity | 0.01 | 1.51300/64.00 | cement layer between plates |
| 33 | sphere | infinity | 0.35 | 1.50510/63.26 | plane-parallel plate |
| 34 | sphere | infinity | 0 | air |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | 0.7 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_1 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 1 | 0.00663 |  | 0.0004 | printed | data of Example 5 in text.md |
| na_2 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 2 | 0.02061 |  | 0.0012 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has one front group in common and two equal rear groups beside each other, one for
  each eye. This file has the front group and one of the rear groups; the other one is the mirror
  image.
- The table prints L = 0.7 for the distance of the two rear axes. The printed condition -L f1/f2 =
  0.56 needs L = 1.4, the value of the other examples, because f1/f2 is -0.4. So the shift is 0.7.
  The printed shifts of the image, 0.01399 and 0.05266, do not follow from the table; it gives
  0.0088 and 0.0432. They are not used.
- The patent calls the changing spaces d1 (here d20), d2 (here d23).
- The table was read by an AI from the text of the patent and traced before it was taken.
