# Autofocus sensor lens, 2 elements, 25.261 mm

- lens: US6847784B2/example-3
- source: US6847784B2
- example: Numerical data 3 in text.md
- type: autofocus sensor lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.261
- magnification: -0.51
- wavelength_um: 0.5876
- reading: AI

## Description

An autofocus sensor lens by Olympus Corporation from the patent "Focus detecting optical system and
camera provided with the same". It has 2 elements with spherical surfaces only. The focal length is
25.261 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.32 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.88 | 2 | 1.52542 / 55.78 | condenser lens, element 1 |
| 2 | -14.96 | 15.44 | air |  |
| 3 | infinity | 0.5 | 1.516 / 64.1 | infrared filter |
| 4 | infinity | 1.06 | air |  |
| 5 | infinity | 0.06 | air | stop |
| 6 | 3.29 | 3.23 | 1.52542 / 55.78 | image lens, element 2 |
| 7 | infinity | 6.03 | air |  |
| 8 | infinity | 0.7 | 1.516 / 64.1 | cover glass |
| 9 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | object at the given distance | -0.51 |  | 0.002 | printed | numerical data 3 in text.md |
| image | paraxial image from the last surface | object at the given distance | 0 | mm | 0.01 | printed | the detector lies on the cover glass |
| f | focal length |  | 25.27 | mm | 0.2 | printed | total length divided by the printed ratio LTL/fl |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 2.91 for the radius of surface 6 (r_7 of the patent), the value of the second
  example. It is 3.29: then the picture falls on the detector within 0.01, the magnification is
  -0.51 as printed, and the ratio of the total length to the focal length is 1.28 as printed. With
  2.91 none of the three fits.
- Surface 1 of the patent is the plane of the film. It is the object here, so the surface numbers
  are one smaller than in the patent.
- The system has two image lenses and two stops side by side, whose axes lie 0.770 beside the main
  axis (stops 0.712). The file has one of them, put on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
