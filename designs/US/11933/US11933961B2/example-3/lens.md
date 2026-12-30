# Stereo endoscope objective, 18 elements, 0.5934 mm

- lens: US11933961B2/example-3
- source: US11933961B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 18
- surfaces: sphere, even asphere, decentered
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.5934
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Aperture: 0.74 mm diameter at the stop.
- Field: image heights up to 0.48.
- Image: surface 36, plane.

| position | object distance | d20 | d23 |
|---|---|---|---|
| 1 | 10 | 0.19277 | 0.65723 |
| 2 | 2 | 0.8 | 0.05 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.3 | 1.88300/40.76 |  |
| 2 | sphere | 2.7003 | 0.61 | air |  |
| 3 | sphere | -2.4659 | 0.3 | 1.81600/46.62 |  |
| 4 | sphere | 2.7009 | 0.61 | 1.92286/18.90 |  |
| 5 | sphere | -18.567 | 0.15 | air |  |
| 6 | even asphere | -4.6983 | 0.3 | 1.51633/64.14 | asphere |
| 7 | sphere | 4.6936 | 0.1025 | air |  |
| 8 | sphere | 2.1908 | 0.73 | 1.69680/55.53 |  |
| 9 | sphere | -15.9753 | 0.1 | air |  |
| 10 | even asphere | -13.1672 | 0.3 | 1.85026/32.27 | asphere |
| 11 | sphere | 4.0126 | 0.95 | 1.49700/81.54 |  |
| 12 | sphere | -2.0357 | 0.1 | air |  |
| 13 | coordinate break |  | 0 |  | axis of one rear group |
| 14 | sphere | -1.1309 | 0.21 | 1.95906/17.47 |  |
| 15 | sphere | 1.5997 | 0.36 | 1.48749/70.23 |  |
| 16 | sphere | -1.3908 | 0.1 | air |  |
| 17 | sphere | infinity | 0.22 | 1.80610/40.92 |  |
| 18 | sphere | 1.5184 | 0.37 | 1.80518/25.42 |  |
| 19 | sphere | -1.4145 | 0.05 | air |  |
| 20 | sphere | infinity | d20 | air | stop |
| 21 | sphere | infinity | 0.31 | 1.80518/25.42 |  |
| 22 | sphere | -6.1791 | 0.24 | 1.53172/48.84 |  |
| 23 | sphere | 1.9254 | d23 | air |  |
| 24 | sphere | 1.4918 | 0.39 | 2.00330/28.27 |  |
| 25 | sphere | 7.166 | 0.05 | air |  |
| 26 | sphere | 1.3286 | 0.33 | 1.77250/49.60 |  |
| 27 | sphere | infinity | 0.23 | 1.80518/25.42 |  |
| 28 | sphere | 1.4096 | 0.13 | air |  |
| 29 | sphere | -18.3946 | 0.21 | 1.95906/17.47 |  |
| 30 | sphere | 0.5534 | 0.56 | 1.48749/70.23 |  |
| 31 | sphere | -1.2753 | 0.1 | air |  |
| 32 | sphere | infinity | 0.45 | 1.51633/64.14 | plane-parallel plate |
| 33 | sphere | infinity | 0.01 | 1.51300/64.00 | cement layer between plates |
| 34 | sphere | infinity | 0.35 | 1.50510/63.26 | plane-parallel plate |
| 35 | sphere | infinity | 0.0006 | air |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -1.0541 | -4.4267E-02 | 6.8814E-03 | 3.0686E-03 |
| 10 | -0.2974 | -2.3416E-02 | -7.5181E-03 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 13 | 0 | 0.7 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dy_1 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 1 | 0.01399 | mm | 0.0014 | printed | data of Example 3 in text.md |
| na_1 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 1 | 0.00776 |  | 0.00047 | printed | data of Example 3 in text.md |
| dy_2 | height of the chief ray in the image, from the rear axis | object point on the front axis, position 2 | 0.05364 | mm | 0.0054 | printed | data of Example 3 in text.md |
| na_2 | numerical aperture at the object | object point on the front axis, in the plane of the shift, position 2 | 0.02563 |  | 0.0015 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The instrument has one front group in common and two equal rear groups beside each other, one for
  each eye. This file has the front group and one of the rear groups; the other one is the mirror
  image.
- The patent calls the changing spaces d1 (here d20), d2 (here d23).
- The table was read by an AI from the text of the patent and traced before it was taken.
