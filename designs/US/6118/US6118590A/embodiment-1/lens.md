# Endoscope objective, 3 elements, 0.50613 mm

- lens: US6118590A/embodiment-1
- source: US6118590A
- example: TABLE 1 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.50613
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Small-type imaging optical
system". It has 3 elements with spherical surfaces only. The focal length is 0.50613 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: surface 18, the face of the picture sensor.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.90135 / 31.55 | element 1 |
| 2 | 0.46 | 0.263 | air |  |
| 3 | infinity | 0.4 | 1.51118 / 50.9 |  |
| 4 | infinity | 0.105 | air |  |
| 5 | 1.75 | 0.57 | 1.84666 / 23.9 | element 2 |
| 6 | -0.95 | 0.02 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.4 | 1.514 / 75 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.2299 | air |  |
| 14 | 1.34 | 0.4699 | 1.84666 / 23.83 | element 3 |
| 15 | infinity | 0.01 | 1.56384 / 60.7 | cement |
| 16 | infinity | 0.4 | 1.511 / 64.14 |  |
| 17 | infinity | 0.0085 | 1.56384 / 60.7 | cement |
| 18 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | paraxial focus from the last surface |  | 0 | mm | 0.1 | printed | TABLE 1 in text.md: the last surface is the sensor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A very small lens for the tip of an endoscope. The patent is about pressing the lens elements from
  flat glass plates.
- The patent prints no focal length, no F-number and no angle. The table is sharp on the axis: the
  paraxial focus lies 0.039 mm in front of the last surface, which is the face of the picture
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
