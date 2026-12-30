# Eyepiece with two parts, 10 times

- lens: US4017159A/table-ii
- source: US4017159A
- example: Table II, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A simple eyepiece for microscopes: one single lens and one cemented pair, with the eye far enough
away for glasses. By American Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 19.8 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.786 / 25.5 |  |
| 2 | 24.439 | 5.384 | 1.523 / 58.6 |  |
| 3 | -24.439 | 0.5 | air |  |
| 4 | 36.331 | 4.738 | 1.523 / 58.6 |  |
| 5 | -36.331 | 23.761 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.2 | printed | claim 1 (10 times: 250 mm divided by 10) |
| bf | distance from the last surface to the image |  | 23.761 | mm | 0.03 | printed | Table II (S_0) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent runs from the focal plane to the eye. This file is turned around: the
  light comes from the eye, and the last thickness ends in the focal plane of the eyepiece.
- The stop is the eye, 19.8 from the lens.
- The patent gives all lengths also as multiples of a number x between 20 and 26 mm. This is the
  printed case x = 23.
- The table was read by an AI from the text of the patent and traced before it was taken.
