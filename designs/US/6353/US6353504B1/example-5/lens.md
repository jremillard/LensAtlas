# Endoscope objective that also works as a magnifier, example 5

- lens: US6353504B1/example-5
- source: US6353504B1
- example: Example 5, table 5, in text.md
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

| position | object distance | d6 | d9 | d17 |
|---|---|---|---|---|
| 1 | 8.9224 | 0.0584 | 1.1039 | 0.7745 |
| 2 | 1.7157 | 0.4539 | 0.0075 | 1.4752 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2567 | 1.8830 / 40.9 |  |
| 2 | 0.8036 | 0.6125 | air |  |
| 3 | 4.3724 | 0.6383 | 1.8052 / 25.4 |  |
| 4 | -5.4262 | 0.5047 | air |  |
| 5 | 2.1172 | 0.3102 | 1.7337 / 54.0 |  |
| 6 | -2.4221 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | -5.183 | 0.2139 | 1.7843 / 26.8 |  |
| 9 | 1.4608 | d9 | air |  |
| 10 | 4.2995 | 0.5669 | 1.7900 / 48.3 |  |
| 11 | -2.7028 | 0.0687 | air |  |
| 12 | 1.9142 | 0.984 | 1.6173 / 60.0 |  |
| 13 | -1.8804 | 0.2139 | 1.7985 / 27.0 |  |
| 14 | 4.4384 | 0.1362 | air |  |
| 15 | -29.9828 | 0.1925 | 1.8830 / 40.8 |  |
| 16 | 2.3651 | 0.5776 | 1.6237 / 47.0 |  |
| 17 | -24.7677 | d17 | air |  |
| 18 | infinity | 0.2059 | 1.5163 / 64.1 |  |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_1 | magnification | position 1 | -0.1054 |  | 0.0007 | printed | table 5 |
| image_1 | image distance from the last surface | position 1 | 0 |  | 0.003 | printed | the picture lies on the last face |
| f_2 | focal length | position 2 | 1.355 |  | 0.004 | printed | table 6 (ratio of the focal lengths), table data are for f = 1 |
| magnification_2 | magnification | position 2 | -0.7979 |  | 0.0007 | printed | table 5 |
| image_2 | image distance from the last surface | position 2 | 0 |  | 0.003 | printed | the picture lies on the last face |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths: the table is printed for a focal length of 1 in the wide state, without a unit. It is
  taken as mm here.
- Image: on the back face of the prism or cover glass in front of the sensor. The table gives it
  there within 0.002.
- Printed ratio of the focal lengths, close state to wide state: 1.355. The table gives the same.
- The last glass block is the cover glass of the sensor.
- Aperture and field: not printed. The aperture is a choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
