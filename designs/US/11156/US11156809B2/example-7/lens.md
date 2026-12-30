# Lens for one eye of a stereo endoscope, 8 elements, 1.048 mm

- lens: US11156809B2/example-7
- source: US11156809B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.048
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for one eye of a stereo endoscope from the patent "Optical system for stereoscopic vision and
endoscope using the same" by OLYMPUS CORPORATION. It has 8 lens elements. One lens moves to focus
from near to far, and at the same time the opening of the stop moves sideways to change the distance
between the two views. A test of a stop that is shifted sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 0.975.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d11 | stop decenter y |
|---|---|---|---|---|
| 1 | 3.1 | 1.11 | 0.31 | -0.55 |
| 2 | 6.1 | 0.68 | 0.75 | 0 |
| 3 | 31 | 0.25 | 1.18 | 0.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.88300/40.78 |  |
| 2 | 1.136 | 1.35 | air |  |
| 3 | 13.38 | 0.46 | 1.77250/49.60 |  |
| 4 | 3.255 | 0.39 | air |  |
| 5 | -15.495 | 0.77 | 1.77250/49.60 |  |
| 6 | -2.684 | 0.96 | air |  |
| 7 | 37.688 | 0.93 | 1.77250/49.60 |  |
| 8 | -3.478 | 0 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 3.058 | 0.77 | 1.88300/40.78 |  |
| 11 | 1.859 | d11 | air |  |
| 12 | 2.776 | 0.76 | 1.77250/49.60 |  |
| 13 | -5.58 | 0.46 | air |  |
| 14 | -3.099 | 0.46 | 1.92286/18.90 |  |
| 15 | 6.198 | 0.15 | air |  |
| 16 | 4.411 | 0.93 | 1.77250/49.60 |  |
| 17 | -3.874 | 0.15 | air |  |
| 18 | infinity | 1.55 | 1.51633/64.10 | plane-parallel plate |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the focusing lens (surfaces 10 to 11) divided by the focal length of the lens, magnitude | position 3 | 7.67 |  | 0.092 | printed | conditional expressions, column Example 7, in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.05 | printed | surface data of Example 7 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.05 | printed | surface data of Example 7 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.05 | printed | surface data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 0.975 is calculated from the printed ratio of the focal length of the
  first negative lens to the image height, -1.32.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The table was read by an AI from the text of the patent and traced before it was taken.
