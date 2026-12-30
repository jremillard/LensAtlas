# Lens for one eye of a stereo endoscope, 11 elements, 1.91 mm

- lens: US11156809B2/example-2
- source: US11156809B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.91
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
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 1.26.
- Image plane at the printed distance, the last thickness.

| position | object distance | d19 | d21 | stop decenter y |
|---|---|---|---|---|
| 1 | 28 | 0.37 | 1.75 | -0.56 |
| 2 | 48 | 0.92 | 1.2 | 0 |
| 3 | 82 | 1.47 | 0.65 | 0.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.28 | air |  |
| 3 | infinity | 0.46 | 1.88300/40.77 |  |
| 4 | 4.503 | 0.65 | air | asphere |
| 5 | -3.438 | 0.28 | 1.64000/60.08 |  |
| 6 | 3.997 | 0.23 | air |  |
| 7 | 19.148 | 0.75 | 1.88300/40.77 |  |
| 8 | -5.571 | 0.28 | 1.49700/81.14 |  |
| 9 | 88.858 | 0.65 | 1.88300/40.77 |  |
| 10 | -31.612 | 0.53 | air |  |
| 11 | 9.769 | 0.65 | 1.88300/40.77 | asphere |
| 12 | -9.207 | 0.28 | air | asphere |
| 13 | infinity | 0.28 | air | stop |
| 14 | 5.891 | 0.32 | 1.92286/18.90 |  |
| 15 | 2.706 | 1.11 | 1.80610/40.93 |  |
| 16 | -6.303 | 0.37 | air | asphere |
| 17 | 13.686 | 0.74 | 1.80610/40.88 | asphere |
| 18 | -3.236 | 0.28 | 1.84666/23.78 |  |
| 19 | 20.792 | d19 | air | asphere |
| 20 | -4.524 | 0.37 | 1.80610/40.88 | asphere |
| 21 | -3.783 | d21 | air | asphere |
| 22 | infinity | 0.37 | 1.51633/64.14 | plane-parallel plate |
| 23 | infinity | 0.02 | 1.51000/64.09 | cement layer between plates |
| 24 | infinity | 0.37 | 1.61061/50.47 | plane-parallel plate |
| 25 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 5.58907E-03 | 3.9511E-03 |
| 11 | 0 | -1.68689E-03 | 0 |
| 12 | 0 | 0 | 0 |
| 16 | 0 | -7.5688E-04 | 0 |
| 17 | 0 | -1.86174E-03 | 0 |
| 19 | 0 | 6.11973E-03 | 0 |
| 20 | 0 | 0 | 0 |
| 21 | 0 | 2.49472E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the focusing lens (surfaces 20 to 21) divided by the focal length of the lens, magnitude | position 3 | 11.65 |  | 0.14 | printed | conditional expressions, column Example 2, in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 2 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 2 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.26 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -4.06.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The table was read by an AI from the text of the patent and traced before it was taken.
