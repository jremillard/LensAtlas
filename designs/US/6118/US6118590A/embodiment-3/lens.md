# Endoscope objective, 3 elements, 0.91404 mm

- lens: US6118590A/embodiment-3
- source: US6118590A
- example: TABLE 3 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.91404
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Small-type imaging optical
system". It has 3 elements with spherical surfaces only. The focal length is 0.91404 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: surface 12, the face of the picture sensor.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.883 / 40.76 | element 1 |
| 2 | 0.675 | 0.31 | air |  |
| 3 | 0.97 | 0.58 | 1.74077 / 27.7 | element 2 |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | infinity | 0.62 | 1.84666 / 23.9 | element 3 |
| 7 | -1.03 | 0.05 | air |  |
| 8 | infinity | 0.62 | 1.514 / 75 |  |
| 9 | infinity | 0.3 | air |  |
| 10 | infinity | 0.4 | 1.5176 / 63.5 |  |
| 11 | infinity | 0.75 | 1.53172 / 48.91 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | paraxial focus from the last surface |  | 0 | mm | 0.1 | printed | TABLE 3 in text.md: the last surface is the sensor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A very small lens for the tip of an endoscope. The patent is about pressing the lens elements from
  flat glass plates.
- The patent prints no focal length, no F-number and no angle. The table is sharp on the axis: the
  paraxial focus lies 0.035 mm in front of the last surface, which is the face of the picture
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
