# Endoscope objective for a bundle of glass fibers, field 120 degrees

- lens: US5777797A/table-iii
- source: US5777797A
- example: Table III, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

An older endoscope objective, whose middle rays meet the glass fibers at an angle of 11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: not given in the text. Use surface 5.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 60.0167 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3133 | 1.81550 / 44.4 |  |
| 2 | 0.5506 | 0.2506 | air |  |
| 3 | 2.3066 | 0.7911 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.0392 | air |  |
| 5 | infinity | 0.6579 | 1.71300 / 53.9 |  |
| 6 | -1.0824 | 0.1801 | air |  |
| 7 | infinity | 0.8224 | 1.62041 / 60.3 |  |
| 8 | -0.8263 | 0.3133 | 1.80517 / 25.4 |  |
| 9 | -1.6009 | 0.4627 | air |  |
| 10 | infinity | 2.3497 | 1.55919 / 64.1 |  |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.004 | printed | Table III: d divided by f_R/f squared times d f/f_R^2 |
| image_height | image height | half field 60.0167 degrees | 0.928 | mm | 0.005 | printed | text after Table III (image size) |
| f_rear | focal length of surfaces 5 to 9 |  | 1.308 | mm | 0.005 | printed | Table III (f_R/f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this lens scaled to a focal length of 1. The unit is called mm here; the patent
  also gives the real image size.
- This is an older lens that the patent shows for comparison.
- The image lies on the last surface, where the bundle of glass fibers begins. The stop is not
  marked. With surface 5 the image height and slope of the middle ray come out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
