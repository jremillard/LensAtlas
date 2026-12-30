# Autofocus sensor lens, 2 elements, 31.092 mm

- lens: US6847784B2/example-1
- source: US6847784B2
- example: Numerical data 1 in text.md
- type: autofocus sensor lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.092
- magnification: -0.51
- wavelength_um: 0.5876
- reading: AI

## Description

An autofocus sensor lens by Olympus Corporation from the patent "Focus detecting optical system and
camera provided with the same". It has 2 elements with spherical surfaces only. The focal length is
31.092 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.6 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.538 / 64 | infrared filter |
| 2 | infinity | 1.6 | air |  |
| 3 | 16.36 | 2 | 1.58423 / 30.49 | condenser lens, element 1 |
| 4 | -16.36 | 16.84 | air |  |
| 5 | infinity | 0.06 | air | stop |
| 6 | 3.49 | 2.84 | 1.58423 / 30.49 | image lens, element 2 |
| 7 | infinity | 5.57 | air |  |
| 8 | infinity | 1.1 | 1.516 / 64.1 | cover glass |
| 9 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.51 |  | 0.03 | printed | numerical data 1 in text.md |
| image | paraxial image from the last surface | object at the given distance | 0 | mm | 0.08 | printed | the detector lies on the cover glass |
| f | focal length |  | 31.17 | mm | 0.2 | printed | total length divided by the printed ratio LTL/fl |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints d_1 = 160. The decimal point is lost, it is 1.60: only then does the picture fall
  on the detector (within 0.07), and the printed ratio of the total length to the focal length,
  1.03, follows.
- Surface 1 of the patent is the plane of the film. It is the object here, so the surface numbers
  are one smaller than in the patent.
- The system has two image lenses and two stops side by side, whose axes lie 0.737 beside the main
  axis (stops 0.697). The file has one of them, put on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
