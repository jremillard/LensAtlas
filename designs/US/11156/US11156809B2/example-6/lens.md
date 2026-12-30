# Lens for one eye of a stereo endoscope, 9 elements, 2.012 mm

- lens: US11156809B2/example-6
- source: US11156809B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.012
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for one eye of a stereo endoscope from the patent "Optical system for stereoscopic vision and
endoscope using the same" by OLYMPUS CORPORATION. It has 9 lens elements. The opening of the stop
lies beside the axis. A test of a stop that is shifted sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 94 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/6 for drawings.
- Field: image heights up to 0.593.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.59 | 1.80610/40.93 |  |
| 2 | 2.356 | 0.82 | air |  |
| 3 | 7.156 | 0.47 | 1.72916/54.68 |  |
| 4 | 3.03 | 0.53 | air |  |
| 5 | 20.454 | 0.86 | 1.88300/40.77 |  |
| 6 | -7.742 | 0.12 | air |  |
| 7 | 5.188 | 0.76 | 1.88300/40.77 |  |
| 8 | 14.724 | 0.41 | air |  |
| 9 | infinity | 0.53 | air | stop |
| 10 | -6.22 | 0.82 | 1.88300/40.77 |  |
| 11 | -5.026 | 0.12 | air |  |
| 12 | -42.83 | 0.82 | 1.88300/40.77 |  |
| 13 | -4.84 | 0.12 | air |  |
| 14 | 6.109 | 1.59 | 1.58913/61.14 |  |
| 15 | -2.461 | 0.41 | 1.92286/18.90 |  |
| 16 | -16.886 | 1.31 | air |  |
| 17 | 11.356 | 0.65 | 1.88300/40.77 |  |
| 18 | infinity | 0.52 | air |  |
| 19 | infinity | 0.59 | 1.51633/64.14 | plane-parallel plate |
| 20 | infinity | 0.02 | 1.51000/64.09 | cement layer between plates |
| 21 | infinity | 0.47 | 1.51009/63.64 | plane-parallel plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image distance from the last surface |  | 0 | mm | 0.02 | printed | surface data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Field: the image height 0.593 is calculated from the printed ratio of the focal length of the
  first negative lens to the image height, -4.93.
- Stop: the instrument has two of these lenses side by side, one for each eye. The stop opening is
  shifted sideways by the printed amount of decentering, -0.59 mm, for the far object at 94 mm. The
  nearer positions have no table.
- The table was read by an AI from the text of the patent and traced before it was taken.
