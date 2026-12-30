# Stereo endoscope objective, 13 elements, 0.4859 mm

- lens: US11249299B2/example-4
- source: US11249299B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere, decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.4859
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
- Stop: surface 12.
- Aperture: 0.344 mm diameter at the stop.
- Field: image heights up to 0.48.
- Image: surface 28, plane.

| position | object distance | d12 | d14 |
|---|---|---|---|
| 1 | 10 | 0.5385 | 0.0847 |
| 2 | 2 | 0.3225 | 0.2803 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.28 | 1.88300/40.76 |  |
| 2 | sphere | 1.5954 | 0.78 | air |  |
| 3 | sphere | -2.836 | 0.25 | 1.72916/54.68 |  |
| 4 | sphere | 3.163 | 0.56 | 1.76182/26.52 |  |
| 5 | sphere | -4.0801 | 0.2748 | air |  |
| 6 | sphere | -22.4094 | 0.31 | 1.85026/32.27 |  |
| 7 | sphere | 2.5977 | 0.69 | 1.58913/61.14 |  |
| 8 | sphere | -2.6295 | 0.05 | air |  |
| 9 | sphere | 6.9935 | 0.35 | 1.81600/46.62 |  |
| 10 | sphere | infinity | 0 | air |  |
| 11 | coordinate break |  | 0 |  | axis of one rear group |
| 12 | sphere | infinity | d12 | air | stop |
| 13 | sphere | -0.6134 | 0.1983 | 1.72916/54.68 |  |
| 14 | sphere | -1.0303 | d14 | air |  |
| 15 | sphere | -32.2876 | 0.1813 | 1.84666/23.78 |  |
| 16 | sphere | 3.7133 | 0.6345 | 1.74100/52.64 |  |
| 17 | sphere | -1.3349 | 0.0453 | air |  |
| 18 | sphere | 4.7228 | 0.2115 | 1.81600/46.62 |  |
| 19 | sphere | 1.15 | 0.6043 | 1.80100/34.97 |  |
| 20 | sphere | -7.5918 | 0.0755 | air |  |
| 21 | sphere | 1.828 | 0.7101 | 1.72916/54.68 |  |
| 22 | sphere | -1.4581 | 0.2115 | 1.92286/18.90 |  |
| 23 | sphere | 2.8612 | 0.3022 | air |  |
| 24 | sphere | infinity | 0.2833 | 1.51633/64.14 | plane-parallel plate |
| 25 | sphere | infinity | 0.0113 | 1.51000/64.05 | cement layer between plates |
| 26 | sphere | infinity | 0.2266 | 1.50510/63.26 | plane-parallel plate |
| 27 | sphere | infinity | 0 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 11 | 0 | 0.7 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dy_1 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 1 | 0.0212 | mm | 0.0021 | printed | data of Example 4 in text.md |
| na_1 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 1 | 0.0061 |  | 0.00037 | printed | data of Example 4 in text.md |
| dy_2 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 2 | 0.0463 | mm | 0.0046 | printed | data of Example 4 in text.md |
| na_2 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 2 | 0.0217 |  | 0.0013 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has one front group in common and two equal rear groups beside each other, one for
  each eye. This file has the front group and one of the rear groups; the other one is the mirror
  image.
- The patent calls the changing spaces d1 (here d12), d2 (here d14).
- The table was read by an AI from the text of the patent and traced before it was taken.
