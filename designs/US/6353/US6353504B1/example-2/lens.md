# Endoscope objective that also works as a magnifier, example 2

- lens: US6353504B1/example-2
- source: US6353504B1
- example: Example 2, table 2, in text.md
- type: endoscope
- elements: 10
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
- Stop: surface 7.
- Numerical aperture at the object 0.01.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d7 | d9 |
|---|---|---|---|---|
| 1 | 8.6983 | 0.7689 | 0.2576 | 0.4109 |
| 2 | 1.6727 | 0.1137 | 1.1375 | 0.1862 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2476 | 1.8830 / 40.9 |  |
| 2 | 0.7273 | 0.4714 | air |  |
| 3 | 22.8131 | 0.6022 | 1.7292 / 54.7 |  |
| 4 | -2.2319 | d4 | air |  |
| 5 | 1.5723 | 0.3346 | 1.4875 / 70.2 |  |
| 6 | -1.2488 | 0 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -3.8154 | 0.2342 | 1.8010 / 35.0 |  |
| 9 | 1.1588 | d9 | air |  |
| 10 | 1.8406 | 0.5687 | 1.7130 / 53.9 |  |
| 11 | -4.4132 | 0.0678 | air |  |
| 12 | 1.3614 | 1.0773 | 1.5163 / 64.1 |  |
| 13 | -1.0451 | 0.2342 | 1.8467 / 23.8 |  |
| 14 | 14.9304 | 0.0243 | air |  |
| 15 | infinity | 0.2409 | 1.7130 / 53.9 |  |
| 16 | 1.4891 | 0.6022 | 1.7847 / 26.3 |  |
| 17 | -18.7405 | 0.5065 | air |  |
| 18 | infinity | 0.2007 | 1.5163 / 64.1 |  |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_1 | magnification | position 1 | -0.1091 |  | 0.0007 | printed | table 2 |
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | the picture lies on the last face |
| f_2 | focal length | position 2 | 1.353 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_2 | magnification | position 2 | -0.8065 |  | 0.0007 | printed | table 2 |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is printed for a focal length of 1 in the wide state, without a unit. It is
  taken as mm here.
- Image: on the back face of the prism or cover glass in front of the sensor. The table gives it
  there within 0.002.
- Printed ratio of the focal lengths, close state to wide state: 1.353. The table gives the same.
- The last glass block is the cover glass of the sensor.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
