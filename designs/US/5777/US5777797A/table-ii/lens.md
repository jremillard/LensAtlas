# Endoscope objective for a bundle of glass fibers, field 120 degrees

- lens: US5777797A/table-ii
- source: US5777797A
- example: Table II, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The middle rays leave nearly parallel to the axis, so that the light enters the glass fibers
straight. By Fuji Photo Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: not given in the text. Use surface 5.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.0083 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5423 | 1.79950 / 44.4 |  |
| 2 | 1.1665 | 1.0884 | air |  |
| 3 | 21.374 | 2.0381 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.0542 | air |  |
| 5 | infinity | 2.0337 | 1.62041 / 60.3 |  |
| 6 | -2.1636 | 1.3558 | air |  |
| 7 | 3.022 | 1.6947 | 1.62041 / 60.3 |  |
| 8 | -2.0079 | 0.5423 | 1.80517 / 25.4 |  |
| 9 | -4.8428 | 1.4755 | air |  |
| 10 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Table II: d divided by f_R/f squared times d f/f_R^2 |
| image_height | image height | half field 60.0083 degrees | 0.8732 | mm | 0.005 | printed | text after Table II (image size) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here; the patent
  also gives the real image size.
- The text prints R6 = -2.136. A digit 6 is lost: with -2.1636 the focal length is 1, the image of
  an object at 15 lies on the last surface, and the printed image size and slope of the middle ray
  come out.
- The printed f_R/f = 3.294 for the rear group does not fit the other printed numbers of the same
  line, which need 2.47. The table gives 2.46.
- The image lies on the last surface, where the bundle of glass fibers begins. The stop is not
  marked. With surface 5 the image height and slope of the middle ray come out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
