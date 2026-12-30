# Endoscope objective that also works as a magnifier, example 4

- lens: US6353504B1/example-4
- source: US6353504B1
- example: Example 4, table 4, in text.md
- type: endoscope
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny zoom lens by Fuji Photo Optical for the tip of an endoscope. In its normal state it shows a
wide view. When two lens groups are moved inside, it focuses on tissue about 1.5 focal lengths away
and shows it nearly in natural size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Numerical aperture at the object 0.01.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 10.5167 | 0.7308 | 0.2029 | 0.125 | 0.5463 |
| 2 | 1.4248 | 0.097 | 0.8366 | 0.4419 | 0.2295 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2375 | 1.8830 / 40.9 |  |
| 2 | 0.7207 | 0.7438 | air |  |
| 3 | infinity | 0.2375 | 1.7847 / 26.3 |  |
| 4 | 1.657 | 0.5903 | 1.5225 / 59.8 |  |
| 5 | -1.5012 | d5 | air |  |
| 6 | 1.9372 | 0.5021 | 1.5725 / 57.7 |  |
| 7 | -1.9588 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -4.0632 | 0.2375 | 1.7550 / 52.3 |  |
| 10 | 1.1789 | d10 | air |  |
| 11 | 1.9154 | 0.5632 | 1.6200 / 36.3 |  |
| 12 | -9.1872 | 0.0679 | air |  |
| 13 | 2.0103 | 0.7192 | 1.4875 / 70.2 |  |
| 14 | -1.5811 | 0.2375 | 1.8340 / 37.2 |  |
| 15 | -11.5561 | 0.0679 | air |  |
| 16 | 2.1307 | 0.7531 | 1.5400 / 59.5 |  |
| 17 | -1.3981 | 0.2375 | 1.8467 / 23.8 |  |
| 18 | -8.7698 | 0.4339 | air |  |
| 19 | infinity | 2.1033 | 1.5163 / 64.1 |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_1 | magnification | position 1 | -0.0901 |  | 0.0007 | printed | table 4 |
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | the picture lies on the last face |
| f_2 | focal length | position 2 | 1.463 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_2 | magnification | position 2 | -0.8667 |  | 0.0007 | printed | table 4 |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is printed for a focal length of 1 in the wide state, without a unit. It is
  taken as mm here.
- Image: on the back face of the prism or cover glass in front of the sensor. The table gives it
  there within 0.002.
- Printed ratio of the focal lengths, close state to wide state: 1.463. The table gives the same.
- The last glass block is a prism that turns the light to the side.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
