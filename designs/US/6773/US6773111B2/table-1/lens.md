# Projection lens with two prisms, scaled to a focal length of 1, table 1

- lens: US6773111B2/table-1
- source: US6773111B2
- example: Table 1, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projector with three reflecting liquid crystal panels, by Fuji. Between its parts
stands a polarizing cube that lets the light for the panels in. A second cube at the end joins the
three colors. It has one focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface. All lengths are scaled so that the focal length is
  1.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8723 | 0.5963 | 1.80400/46.6 |  |
| 2 | 9.6811 | 0.0394 | air |  |
| 3 | 2.3002 | 0.1758 | 1.72916/54.7 |  |
| 4 | 1.55 | 0.3041 | air |  |
| 5 | 2.5032 | 0.1311 | 1.71300/53.9 |  |
| 6 | 1.3432 | 0.5984 | air |  |
| 7 | -4.131 | 0.1102 | 1.84666/23.8 |  |
| 8 | 2.2292 | 1.1657 | air |  |
| 9 | -68.8553 | 0.4177 | 1.51823/58.9 |  |
| 10 | -2.0708 | 1.7894 | air |  |
| 11 | 4.9811 | 0.1013 | 1.81600/46.6 |  |
| 12 | 1.3893 | 0.2419 | 1.84666/23.8 |  |
| 13 | -11.8725 | 0.1268 | air |  |
| 14 | infinity | 0.1506 | air | stop |
| 15 | -2.6658 | 0.3546 | 1.84666/23.8 |  |
| 16 | -0.8822 | 0.1013 | 1.74000/28.3 |  |
| 17 | 3.4543 | 0.0266 | air |  |
| 18 | 5.9538 | 0.4559 | 1.51633/64.1 |  |
| 19 | -0.8721 | 0.1013 | 1.84666/23.8 |  |
| 20 | -1.5168 | 0.1162 | air |  |
| 21 | infinity | 2.0137 | 1.51633/64.1 |  |
| 22 | infinity | 0.1162 | air |  |
| 23 | 27.4024 | 0.4334 | 1.60300/65.4 |  |
| 24 | -2.2591 | 0.0156 | air |  |
| 25 | 3.4275 | 0.5825 | 1.49700/81.5 |  |
| 26 | -1.9512 | 0.1102 | 1.84666/23.8 |  |
| 27 | -10.7451 | 0.2546 | air |  |
| 28 | infinity | 0.1624 | 1.51633/64.1 |  |
| 29 | infinity | 0.1 | air |  |
| 30 | infinity | 1.9362 | 1.49700/81.5 |  |
| 31 | infinity | 0.15 | air |  |
| 32 | infinity | 0.07 | 1.51633/64.1 |  |
| 33 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 0 | mm | 0.01 | printed | Table 1 ends at the panel |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1. The patent does not say it, but it follows from the
  table within 0.0001.
- The last surface is where the picture lies: the paraxial focus falls on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
