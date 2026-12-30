# Zoom projection lens with two prisms, scaled to a focal length of 1, table 2

- lens: US6773111B2/table-2
- source: US6773111B2
- example: Table 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector with three reflecting liquid crystal panels, by Fuji. Between its parts
stands a polarizing cube that lets the light for the panels in. A second cube at the end joins the
three colors. This one is a zoom lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. All lengths are scaled so that the shortest focal
  length is 1.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d8 | d12 | d15 | d17 |
|---|---|---|---|---|
| 1 | 0.4155 | 0.8364 | 0.2222 | 0.1912 |
| 2 | 0.264 | 0.7048 | 0.414 | 0.2825 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0525 | 0.28 | 1.72916/54.7 |  |
| 2 | 9.4576 | 0.0086 | air |  |
| 3 | 1.5702 | 0.0772 | 1.58913/61.1 |  |
| 4 | 0.9039 | 0.3191 | air |  |
| 5 | -26.2322 | 0.0656 | 1.71736/29.5 |  |
| 6 | 0.8764 | 0.3092 | air |  |
| 7 | -1.7652 | 0.0618 | 1.49700/81.5 |  |
| 8 | 3.9824 | d8 | air |  |
| 9 | 20.7288 | 0.217 | 1.84666/23.8 |  |
| 10 | -2.2248 | 0.0084 | air |  |
| 11 | 2.3436 | 0.1351 | 1.84666/23.8 |  |
| 12 | 10.9024 | d12 | air |  |
| 13 | 1.3107 | 0.0367 | 1.84666/23.8 |  |
| 14 | 0.7301 | 0.2353 | 1.61772/49.8 |  |
| 15 | -2.3714 | d15 | air |  |
| 16 | 1.3065 | 0.0367 | 1.84666/23.8 |  |
| 17 | 0.8124 | d17 | air |  |
| 18 | -0.8178 | 0.0444 | 1.84666/23.8 |  |
| 19 | 1.3456 | 0.1463 | 1.71300/53.9 |  |
| 20 | -1.0237 | 0.0633 | air |  |
| 21 | infinity | 1.0557 | 1.51633/64.1 |  |
| 22 | infinity | 0.0633 | air |  |
| 23 | 4.0684 | 0.1959 | 1.80100/35.0 |  |
| 24 | -2.6913 | 0.0084 | air |  |
| 25 | 2.4213 | 0.1605 | 1.84666/23.8 |  |
| 26 | 10.1662 | 0.1301 | air |  |
| 27 | infinity | 0.045 | 1.51633/64.1 |  |
| 28 | infinity | 0.015 | air |  |
| 29 | infinity | 0.045 | 1.51633/64.1 |  |
| 30 | infinity | 0.05 | air |  |
| 31 | infinity | 1.0557 | 1.49700/81.5 |  |
| 32 | infinity | 0.08 | air |  |
| 33 | infinity | 0.0367 | 1.51633/64.1 |  |
| 34 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial image from the last surface | position 1 | 0 | mm | 0.001 | printed | Table 2 ends at the panel |
| bf_2 | paraxial image from the last surface | position 2 | 0 | mm | 0.001 | printed | Table 2 ends at the panel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1. The patent does not say it, but it follows from the
  table within 0.0001.
- The last surface is where the picture lies: the paraxial focus falls on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
