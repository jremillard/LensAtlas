# Lens for one eye of a stereo endoscope, 10 elements, 1.997 mm

- lens: US11156809B2/example-4
- source: US11156809B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.997
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for one eye of a stereo endoscope from the patent "Optical system for stereoscopic vision and
endoscope using the same" by OLYMPUS CORPORATION. It has 10 lens elements. One lens moves to focus
from near to far, and at the same time the opening of the stop moves sideways to change the distance
between the two views. A test of a stop that is shifted sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 1.2.
- Image plane at the printed distance, the last thickness.

| position | object distance | d18 | d20 | stop decenter y |
|---|---|---|---|---|
| 1 | 38 | 0.43 | 1.29 | -0.68 |
| 2 | 60 | 0.81 | 0.91 | 0 |
| 3 | 96 | 1.19 | 0.53 | 0.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.48 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.29 | air |  |
| 3 | 8.871 | 0.48 | 1.80610/40.93 |  |
| 4 | 3.942 | 0.68 | air | asphere |
| 5 | -3.489 | 0.34 | 1.76450/49.10 |  |
| 6 | 4.269 | 0.3 | air | asphere |
| 7 | 21.441 | 1.08 | 1.88300/40.77 |  |
| 8 | -2.754 | 0.27 | 1.52249/59.84 |  |
| 9 | -19.593 | 0.29 | air |  |
| 10 | 7.802 | 0.77 | 1.88300/40.77 | asphere |
| 11 | -10.862 | 0.21 | air |  |
| 12 | infinity | 0.35 | air | stop |
| 13 | 17.863 | 0.34 | 1.84666/23.78 |  |
| 14 | 3.027 | 1.06 | 1.88300/40.77 |  |
| 15 | -5.756 | 0.26 | air |  |
| 16 | -19.045 | 0.29 | 1.84666/23.78 |  |
| 17 | 2.525 | 1.06 | 1.88300/40.77 |  |
| 18 | -9.983 | d18 | air | asphere |
| 19 | -5.582 | 0.36 | 1.67790/54.89 |  |
| 20 | -4.161 | d20 | air | asphere |
| 21 | infinity | 0.39 | 1.51633/64.14 | plane-parallel plate |
| 22 | infinity | 0.01 | 1.51000/64.09 | cement layer between plates |
| 23 | infinity | 0.39 | 1.61061/50.47 | plane-parallel plate |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 3.38719E-03 | 1.54687E-03 |
| 6 | 0 | 2.20409E-03 | 0 |
| 10 | 0 | -2.32878E-03 | 1.18533E-04 |
| 18 | 0 | 5.19576E-03 | 5.22167E-04 |
| 20 | 0 | 5.05269E-03 | -2.80411E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 4 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 4 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.2 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -7.69.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The printed ratio of focal lengths, 5.72, is not met: the table gives 10.59. The image stands
  still at all three object distances, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
