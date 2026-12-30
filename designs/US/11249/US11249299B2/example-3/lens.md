# Stereo endoscope objective, 13 elements, 0.4667 mm

- lens: US11249299B2/example-3
- source: US11249299B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere, decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.4667
- wavelength_um: 0.5876
- reading: AI

## Description

A stereo endoscope objective, one of two channels from the patent "Stereoscopic vision optical
system and endoscope using the same" by OLYMPUS CORPORATION. It has 13 lens elements. The front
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
- Stop: surface 13.
- Aperture: 0.32 mm diameter at the stop.
- Field: image heights up to 0.48.
- Image: surface 29, plane.

| position | object distance | d13 | d15 |
|---|---|---|---|
| 1 | 10 | 0.3148 | 0.0759 |
| 2 | 2 | 0.1605 | 0.2304 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.28 | 1.88300/40.76 |  |
| 2 | sphere | 1.3245 | 0.57 | air |  |
| 3 | sphere | -10.8074 | 0.25 | 1.72916/54.68 |  |
| 4 | sphere | 7.683 | 0.1 | air |  |
| 5 | sphere | 3.377 | 0.53 | 1.76182/26.52 |  |
| 6 | sphere | 6.0187 | 0.1558 | air |  |
| 7 | sphere | -7.4569 | 0.31 | 1.85026/32.27 |  |
| 8 | sphere | 8.3598 | 0.69 | 1.58913/61.14 |  |
| 9 | sphere | -1.9473 | 0.05 | air |  |
| 10 | sphere | 6.9935 | 0.35 | 1.81600/46.62 |  |
| 11 | sphere | infinity | 0 | air |  |
| 12 | coordinate break |  | 0 |  | axis of one rear group |
| 13 | sphere | infinity | d13 | air | stop |
| 14 | sphere | -0.5469 | 0.2976 | 1.72916/54.68 |  |
| 15 | sphere | -1.0415 | d15 | air |  |
| 16 | sphere | -7.3521 | 0.174 | 1.80518/25.42 |  |
| 17 | sphere | 1.0078 | 0.5184 | 1.74100/52.64 |  |
| 18 | sphere | -1.2793 | 0.0435 | air |  |
| 19 | sphere | 3.0136 | 0.192 | 1.81600/46.62 |  |
| 20 | sphere | 2.3399 | 0.4608 | 1.84666/23.78 |  |
| 21 | sphere | -6.6867 | 0.0725 | air |  |
| 22 | sphere | 1.2174 | 0.624 | 1.81600/46.62 |  |
| 23 | sphere | 13.326 | 0.2031 | 1.92286/18.90 |  |
| 24 | sphere | 0.6192 | 0.2901 | air |  |
| 25 | sphere | infinity | 0.2719 | 1.51633/64.14 | plane-parallel plate |
| 26 | sphere | infinity | 0.0109 | 1.51000/64.05 | cement layer between plates |
| 27 | sphere | infinity | 0.2176 | 1.50510/63.26 | plane-parallel plate |
| 28 | sphere | infinity | 0 | air |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 12 | 0 | 0.7 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dy_1 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 1 | 0.0171 | mm | 0.0017 | printed | data of Example 3 in text.md |
| na_1 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 1 | 0.0058 |  | 0.00035 | printed | data of Example 3 in text.md |
| dy_2 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 2 | 0.0441 | mm | 0.0044 | printed | data of Example 3 in text.md |
| na_2 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 2 | 0.021 |  | 0.0013 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has one front group in common and two equal rear groups beside each other, one for
  each eye. This file has the front group and one of the rear groups; the other one is the mirror
  image.
- The patent calls the changing spaces d1 (here d13), d2 (here d15).
- The table was read by an AI from the text of the patent and traced before it was taken.
