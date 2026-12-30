# Lens for one eye of a stereo endoscope, 11 elements, 2.001 mm

- lens: US11156809B2/example-8
- source: US11156809B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.001
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for one eye of a stereo endoscope from the patent "Optical system for stereoscopic vision and
endoscope using the same" by OLYMPUS CORPORATION. It has 11 lens elements. One lens moves to focus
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
- Field: image heights up to 1.33.
- Image plane at the printed distance, the last thickness.

| position | object distance | d18 | d20 | stop decenter y |
|---|---|---|---|---|
| 1 | 32 | 0.44 | 1.59 | -0.47 |
| 2 | 49 | 0.91 | 1.12 | 0 |
| 3 | 75 | 1.38 | 0.65 | 0.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.54 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.32 | air |  |
| 3 | infinity | 0.54 | 1.80610/40.93 |  |
| 4 | 4.835 | 0.75 | air | asphere |
| 5 | -2.906 | 0.38 | 1.74320/49.30 |  |
| 6 | 8.364 | 0.41 | air | asphere |
| 7 | 11.998 | 1.28 | 1.90525/35.04 |  |
| 8 | -2.518 | 0.3 | 1.80610/40.93 |  |
| 9 | -21.745 | 0.22 | air |  |
| 10 | 13.248 | 0.54 | 1.88300/40.77 | asphere |
| 11 | -7.12 | 0.48 | air |  |
| 12 | infinity | 0.59 | air | stop |
| 13 | 20.218 | 0.38 | 1.84666/23.78 |  |
| 14 | 3.373 | 1.29 | 1.88300/40.77 |  |
| 15 | -7.247 | 0.43 | air |  |
| 16 | -30.128 | 0.32 | 1.84666/23.78 |  |
| 17 | 2.567 | 1.07 | 1.88300/40.77 |  |
| 18 | -12.528 | d18 | air | asphere |
| 19 | -6.187 | 0.4 | 1.80625/40.91 |  |
| 20 | -5.035 | d20 | air | asphere |
| 21 | 8.595 | 0.54 | 1.88300/40.77 |  |
| 22 | infinity | 0.43 | 1.51633/64.14 | plane-parallel plate |
| 23 | infinity | 0.02 | 1.51000/64.09 | cement layer between plates |
| 24 | infinity | 0.43 | 1.61061/50.47 | plane-parallel plate |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 3.85858E-03 | -1.44437E-04 |
| 6 | 0 | 1.0777E-04 | 0 |
| 10 | 0 | -3.2392E-03 | -1.27041E-04 |
| 18 | 0 | 2.33721E-03 | 2.68218E-04 |
| 20 | 0 | 2.81925E-03 | -4.42669E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the focusing lens (surfaces 19 to 20) divided by the focal length of the lens, magnitude | position 2 | 14.43 |  | 0.17 | printed | conditional expressions, column Example 8, in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 8 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 8 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 8 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.33 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -4.52.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The table was read by an AI from the text of the patent and traced before it was taken.
