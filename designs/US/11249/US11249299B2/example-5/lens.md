# Stereo endoscope objective, 12 elements, 0.4532 mm

- lens: US11249299B2/example-5
- source: US11249299B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere, decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.4532
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective, one of two channels from the patent "Stereoscopic vision optical
system and endoscope using the same" by OLYMPUS CORPORATION. It has 12 lens elements. The front
group is an afocal attachment in common for both eyes. Behind it the axis moves sideways by half the
distance of the two rear groups. One lens moves to focus from the far to the near object. A test of
shifted lens groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: 0.252 mm diameter at the stop.
- Field: image heights up to 0.42.
- Image: surface 27, plane.

| position | object distance | d11 | d13 |
|---|---|---|---|
| 1 | 10 | 0.3099 | 0.0671 |
| 2 | 2 | 0.1163 | 0.2607 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.28 | 1.88300/40.76 |  |
| 2 | sphere | 1.697 | 0.53 | air |  |
| 3 | sphere | -6.3656 | 0.24 | 1.95906/17.47 |  |
| 4 | sphere | 6.9557 | 0.122 | air |  |
| 5 | sphere | -134.6132 | 0.2 | 1.80518/25.42 |  |
| 6 | sphere | 4.7777 | 0.55 | 2.00330/28.27 |  |
| 7 | sphere | -2.6535 | 0.05 | air |  |
| 8 | sphere | 9.1945 | 0.25 | 1.81600/46.62 |  |
| 9 | sphere | infinity | 0 | air |  |
| 10 | coordinate break |  | 0 |  | axis of one rear group |
| 11 | sphere | infinity | d11 | air | stop |
| 12 | sphere | -0.4413 | 0.1189 | 1.56873/63.10 |  |
| 13 | sphere | -0.8733 | d13 | air |  |
| 14 | sphere | 4.1891 | 0.1358 | 1.84666/23.78 |  |
| 15 | sphere | 0.8015 | 0.4075 | 1.78800/47.37 |  |
| 16 | sphere | -1.1624 | 0.0272 | air |  |
| 17 | sphere | 1.8918 | 0.2264 | 1.80610/40.92 |  |
| 18 | sphere | -0.816 | 0.2717 | 1.81600/46.62 |  |
| 19 | sphere | -55.0403 | 0.0453 | air |  |
| 20 | sphere | 1.1662 | 0.4415 | 1.74100/52.64 |  |
| 21 | sphere | -0.852 | 0.1189 | 1.78472/25.68 |  |
| 22 | sphere | 1.1256 | 0.1811 | air |  |
| 23 | sphere | infinity | 0.1698 | 1.51633/64.14 | plane-parallel plate |
| 24 | sphere | infinity | 0.0068 | 1.51000/64.05 | cement layer between plates |
| 25 | sphere | infinity | 0.1358 | 1.50510/63.26 | plane-parallel plate |
| 26 | sphere | infinity | 0 | air |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 0 | 0.7 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dy_1 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 1 | 0.026 | mm | 0.0026 | printed | data of Example 5 in text.md |
| na_1 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 1 | 0.0061 |  | 0.00037 | printed | data of Example 5 in text.md |
| dy_2 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 2 | 0.0588 | mm | 0.0059 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has one front group in common and two equal rear groups beside each other, one for
  each eye. This file has the front group and one of the rear groups; the other one is the mirror
  image.
- Aperture: the table prints a stop diameter of 0.432, but the printed numerical aperture at the far
  object, 0.0061, needs 0.252. With it the image is sharp, so it is used. For the near object the
  patent prints 0.2607, which is a copy of the space d2.
- The patent calls the changing spaces d1 (here d11), d2 (here d13).
- The table was read by an AI from the text of the patent and traced before it was taken.
