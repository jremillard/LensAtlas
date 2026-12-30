# Endoscope objective that also works as a magnifier, example 3

- lens: US6353504B1/example-3
- source: US6353504B1
- example: Example 3, table 3, in text.md
- type: endoscope
- elements: 9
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
| 1 | 10.4774 | 0.7137 | 0.2009 | 0.1233 | 0.5576 |
| 2 | 1.4871 | 0.0663 | 0.8483 | 0.4532 | 0.2276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2704 | 1.8830 / 40.9 |  |
| 2 | 0.7039 | 0.4557 | air |  |
| 3 | infinity | 0.2366 | 1.7847 / 25.7 |  |
| 4 | 1.4303 | 0.6827 | 1.6204 / 60.3 |  |
| 5 | -1.7002 | d5 | air |  |
| 6 | 2.1876 | 0.5408 | 1.5891 / 61.1 |  |
| 7 | -1.6275 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -9.6848 | 0.2366 | 1.7550 / 52.3 |  |
| 10 | 1.0736 | d10 | air |  |
| 11 | 1.4196 | 0.676 | 1.5163 / 64.1 |  |
| 12 | -12.5825 | 0.2102 | air |  |
| 13 | 1.5114 | 1.1356 | 1.4875 / 70.2 |  |
| 14 | -0.9768 | 0.2366 | 1.8467 / 23.8 |  |
| 15 | -3.2433 | 1.3135 | air |  |
| 16 | infinity | 0.2028 | 1.5163 / 64.1 |  |
| 17 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_1 | magnification | position 1 | -0.0905 |  | 0.0007 | printed | table 3 |
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | the picture lies on the last face |
| f_2 | focal length | position 2 | 1.466 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_2 | magnification | position 2 | -0.85 |  | 0.0007 | printed | table 3 |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is printed for a focal length of 1 in the wide state, without a unit. It is
  taken as mm here.
- Image: on the back face of the prism or cover glass in front of the sensor. The table gives it
  there within 0.002.
- Printed ratio of the focal lengths, close state to wide state: 1.466. The table gives the same.
- The last glass block is the cover glass of the sensor.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
