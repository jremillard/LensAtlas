# Lens for one eye of a stereo endoscope, 8 elements, 2.005 mm

- lens: US11156809B2/example-5
- source: US11156809B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 2.005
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 1.67.
- Image plane at the printed distance, the last thickness.

| position | object distance | d16 | d18 | stop decenter y |
|---|---|---|---|---|
| 1 | 47.4 | 0.62 | 1.77 | -0.61 |
| 2 | 74.4 | 0.96 | 1.43 | 0 |
| 3 | 135.3 | 1.3 | 1.09 | 0.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.68 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.41 | air |  |
| 3 | 5.543 | 0.68 | 1.88300/40.77 |  |
| 4 | 2.706 | 1.35 | air | asphere |
| 5 | -5.999 | 0.41 | 1.72916/54.68 |  |
| 6 | 5.069 | 0.54 | air |  |
| 7 | -23.653 | 1.87 | 1.88300/40.77 |  |
| 8 | -5.645 | 0.14 | air |  |
| 9 | 6.84 | 2.14 | 1.88300/40.77 |  |
| 10 | -44.61 | 0.41 | air |  |
| 11 | infinity | 0.54 | air | stop |
| 12 | -5.491 | 1.35 | 1.80610/40.88 | asphere |
| 13 | -3.788 | 0.53 | air | asphere |
| 14 | 33.574 | 0.47 | 1.92286/18.90 |  |
| 15 | 3.653 | 1.49 | 1.78650/50.00 |  |
| 16 | -5.011 | d16 | air |  |
| 17 | -10.86 | 0.54 | 1.88300/40.77 | asphere |
| 18 | -8.339 | d18 | air | asphere |
| 19 | infinity | 0.54 | 1.51633/64.14 | plane-parallel plate |
| 20 | infinity | 0.03 | 1.51000/64.09 | cement layer between plates |
| 21 | infinity | 0.54 | 1.61061/50.47 | plane-parallel plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.158 | 2.28893E-03 | 0 |
| 12 | 0 | -4.03825E-03 | 0 |
| 13 | 0 | 2.33195E-03 | 2.97252E-04 |
| 17 | 0 | 1.20236E-03 | -3.76364E-04 |
| 18 | 0 | 2.63004E-03 | -3.15932E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the focusing lens (surfaces 17 to 18) divided by the focal length of the lens, magnitude | position 1 | 18.37 |  | 0.22 | printed | conditional expressions, column Example 5, in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 5 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 5 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.67 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -4.03.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The table was read by an AI from the text of the patent and traced before it was taken.
