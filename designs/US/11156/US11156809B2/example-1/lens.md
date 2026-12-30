# Lens for one eye of a stereo endoscope, 10 elements, 2.004 mm

- lens: US11156809B2/example-1
- source: US11156809B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.004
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
- Field: image heights up to 1.42.
- Image plane at the printed distance, the last thickness.

| position | object distance | d18 | d20 | stop decenter y |
|---|---|---|---|---|
| 1 | 27 | 0.41 | 1.66 | -0.51 |
| 2 | 49 | 0.92 | 1.15 | 0 |
| 3 | 109 | 1.43 | 0.64 | 0.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.54 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.33 | air |  |
| 3 | infinity | 0.54 | 1.80610/40.93 |  |
| 4 | 4.508 | 0.76 | air | asphere |
| 5 | -3.795 | 0.38 | 1.74320/49.30 |  |
| 6 | 5.082 | 0.41 | air | asphere |
| 7 | 13.931 | 1.13 | 1.88300/40.77 |  |
| 8 | -3.163 | 0.3 | 1.56384/60.67 |  |
| 9 | -22.034 | 0.47 | air |  |
| 10 | 8.643 | 0.87 | 1.88300/40.77 | asphere |
| 11 | -11.714 | 0.55 | air |  |
| 12 | infinity | 0.56 | air | stop |
| 13 | 19.694 | 0.38 | 1.84666/23.78 |  |
| 14 | 3.021 | 1.14 | 1.88300/40.77 |  |
| 15 | -6.629 | 0.33 | air |  |
| 16 | -21.997 | 0.33 | 1.84666/23.78 |  |
| 17 | 3.013 | 1.09 | 1.88300/40.77 |  |
| 18 | -12.587 | d18 | air | asphere |
| 19 | -7.252 | 0.41 | 1.80610/40.88 |  |
| 20 | -5.308 | d20 | air | asphere |
| 21 | infinity | 0.44 | 1.51633/64.14 | plane-parallel plate |
| 22 | infinity | 0.02 | 1.51000/64.09 | cement layer between plates |
| 23 | infinity | 0.44 | 1.61061/50.47 | plane-parallel plate |
| 24 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 3.44251E-03 | 6.78741E-04 |
| 6 | 0 | -9.26457E-04 | 0 |
| 10 | 0 | -2.39432E-03 | -4.61608E-05 |
| 18 | 0 | 4.14838E-03 | 2.89674E-04 |
| 20 | 0 | 2.73075E-03 | -1.43734E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the focusing lens (surfaces 19 to 20) divided by the focal length of the lens, magnitude | position 1 | 11.17 |  | 0.13 | printed | conditional expressions, column Example 1, in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 1 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 1 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.42 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -3.94.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The table was read by an AI from the text of the patent and traced before it was taken.
