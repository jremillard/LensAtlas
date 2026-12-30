# Lens for one eye of a stereo endoscope, 7 elements, 1.997 mm

- lens: US11156809B2/example-3
- source: US11156809B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.997
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for one eye of a stereo endoscope from the patent "Optical system for stereoscopic vision and
endoscope using the same" by OLYMPUS CORPORATION. It has 7 lens elements. One lens moves to focus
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
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 1.41.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d14 | stop decenter y |
|---|---|---|---|---|
| 1 | 34.2 | 0.89 | 0.82 | -0.51 |
| 2 | 52.4 | 0.79 | 0.92 | 0 |
| 3 | 114 | 0.69 | 1.02 | 0.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.57 | 1.76823/72.24 | plane-parallel plate |
| 2 | infinity | 0.57 | air |  |
| 3 | infinity | 0.57 | 1.88300/40.77 |  |
| 4 | 1.824 | 0.91 | air | asphere |
| 5 | -18.683 | 2.72 | 1.49700/81.14 |  |
| 6 | -7.381 | 0.11 | air |  |
| 7 | 5.073 | 1.6 | 1.80610/40.93 |  |
| 8 | -16.634 | 0.34 | air |  |
| 9 | infinity | 0.34 | air | stop |
| 10 | 45.292 | 1.37 | 1.76450/49.10 | asphere |
| 11 | -4.718 | d11 | air | asphere |
| 12 | 18.854 | 0.4 | 1.89286/20.36 |  |
| 13 | 2.28 | 1.14 | 1.59522/67.74 |  |
| 14 | -22.92 | d14 | air |  |
| 15 | 8.328 | 1.14 | 1.88300/40.77 |  |
| 16 | 13.94 | 0.68 | air | asphere |
| 17 | infinity | 0.46 | 1.51633/64.14 | plane-parallel plate |
| 18 | infinity | 0.02 | 1.51000/64.09 | cement layer between plates |
| 19 | infinity | 0.46 | 1.61061/50.47 | plane-parallel plate |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.284 | 1.68509E-03 | -1.60078E-03 |
| 10 | 0 | -3.36652E-03 | -1.66125E-04 |
| 11 | 0 | 4.59119E-03 | -2.35695E-04 |
| 16 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | paraxial image distance from the last surface | position 1 | 0 | mm | 0.02 | printed | surface data of Example 3 in text.md |
| image_2 | paraxial image distance from the last surface | position 2 | 0 | mm | 0.02 | printed | surface data of Example 3 in text.md |
| image_3 | paraxial image distance from the last surface | position 3 | 0 | mm | 0.02 | printed | surface data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 1.41 is calculated from the printed ratio of the focal length of the first
  negative lens to the image height, -1.47.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening of
  each is shifted sideways by the printed "amount of decentering" and moves together with the focus,
  which changes the stereo base. Lens and picture stay centered. Which side is negative makes no
  difference to one channel.
- The printed ratio of focal lengths, 8.7, is not met: the table gives 9.076. The image stands still
  at all three object distances, so the table is right.
- The patent calls the changing spaces d12 and d15; the table marks surfaces 11 and 14 as variable.
- The table was read by an AI from the text of the patent and traced before it was taken.
