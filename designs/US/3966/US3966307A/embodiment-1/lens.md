# Camera lens, 5 elements, 1 mm, f/4.5

- lens: US3966307A/embodiment-1
- source: US3966307A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3186 | 0.0225 | 1.48749 / 70.1 | element 1 |
| 2 | 2.5394 | 0.0112 | air |  |
| 3 | -0.9987 | 0.011 | 1.74 / 31.7 | element 2 |
| 4 | 1.2312 | 0.002 | air |  |
| 5 | 0.3283 | 0.023 | 1.52542 / 64.5 | element 3 |
| 6 | infinity | 0.3649 | air |  |
| 7 | -0.1408 | 0.01 | 1.51874 / 64.5 | element 4 |
| 8 | infinity | 0.014 | air |  |
| 9 | 0.6388 | 0.02 | 1.57309 / 42.6 | element 5 |
| 10 | -0.4795 | 0.3412 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.3412 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.8394 for the radius of surface 2, also in the claims. With it the focal length
  is 0.970 and the image distance 0.322. With 2.5394 they are 0.999 and 0.3410, as printed. No other
  single digit of the table brings both so close, but the change is not confirmed by another number
  of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
