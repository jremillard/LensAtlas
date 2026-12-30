# Endoscope objective, 4 elements, 0.9271 mm

- lens: US6118590A/embodiment-2
- source: US6118590A
- example: TABLE 2 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9271
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Small-type imaging optical
system". It has 4 elements with spherical surfaces only. The focal length is 0.9271 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: surface 14, the face of the picture sensor.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3428 | 1.883 / 40.78 | element 1 |
| 2 | 0.6603 | 0.5764 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 5.7 | 0.7 | 1.75512 / 45.6 | element 2 |
| 6 | -1.35 | 0.1123 | air |  |
| 7 | infinity | 0.4 | 1.52287 / 59.89 | stop |
| 8 | infinity | 0.2102 | air |  |
| 9 | 3.1923 | 0.2566 | 1.84666 / 23.83 | element 3 |
| 10 | 1.1 | 1.2 | 1.5176 / 63.5 | element 4 |
| 11 | -1.7357 | 0.377 | air |  |
| 12 | infinity | 1.6 | 1.5176 / 63.5 |  |
| 13 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 14 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | paraxial focus from the last surface |  | 0 | mm | 0.1 | printed | TABLE 2 in text.md: the last surface is the sensor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A very small lens for the tip of an endoscope. The patent is about pressing the lens elements from
  flat glass plates.
- The patent prints no focal length, no F-number and no angle. The table is sharp on the axis: the
  paraxial focus lies 0.076 mm behind the last surface, which is the face of the picture sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
