# Endoscope objective that also works as a magnifier, example 1

- lens: US6353504B1/example-1
- source: US6353504B1
- example: Example 1, table 1, in text.md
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

| position | object distance | d5 | d7 | d10 |
|---|---|---|---|---|
| 1 | 10.4159 | 0.8375 | 0.224 | 0.7827 |
| 2 | 1.391 | 0.1382 | 1.4271 | 0.2789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2352 | 1.8830 / 40.9 |  |
| 2 | 0.709 | 0.7392 | air |  |
| 3 | infinity | 0.2352 | 1.8010 / 35.0 |  |
| 4 | 1.3406 | 0.793 | 1.4875 / 70.2 |  |
| 5 | -1.3406 | d5 | air |  |
| 6 | 1.9743 | 0.672 | 1.4875 / 70.2 |  |
| 7 | -1.9743 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | infinity | 0.2016 | 1.7550 / 52.3 |  |
| 10 | 1.2775 | d10 | air |  |
| 11 | 1.5301 | 0.5846 | 1.6200 / 36.3 |  |
| 12 | infinity | 0.0672 | air |  |
| 13 | 3.196 | 0.7258 | 1.4875 / 70.2 |  |
| 14 | -0.9583 | 0.2352 | 1.7859 / 44.2 |  |
| 15 | infinity | 0.0672 | air |  |
| 16 | 1.557 | 0.7795 | 1.4875 / 70.2 |  |
| 17 | -1.557 | 0.2352 | 1.8467 / 23.8 |  |
| 18 | -7.0392 | 0.603 | air |  |
| 19 | infinity | 2.0832 | 1.5163 / 64.1 |  |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_1 | magnification | position 1 | -0.091 |  | 0.0007 | printed | table 1 |
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | the picture lies on the last face |
| f_2 | focal length | position 2 | 1.431 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_2 | magnification | position 2 | -0.8741 |  | 0.0007 | printed | table 1 |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is printed for a focal length of 1 in the wide state, without a unit. It is
  taken as mm here.
- Image: on the back face of the prism or cover glass in front of the sensor. The table gives it
  there within 0.002.
- Printed ratio of the focal lengths, close state to wide state: 1.431. The table gives the same.
- The last glass block is a prism that turns the light to the side.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
