# Measuring lens, telecentric on both sides, 0.2x, version 2

- lens: US6639653B2/embodiment-2
- source: US6639653B2
- example: Embodiment 2 (Table 3), in text.md
- type: inspection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.02
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for measuring parts with a camera, by Mitutoyo. The center rays are parallel to the axis on
both sides (double telecentric), so the size of the picture does not change when the part or the
camera is a little out of focus. The front group and the rear group have a common focus, where the
stop stands: together they have no focal length. The patent prints how far the center rays are off
the parallel: less than 0.003 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 151.702 from surface 1.
- Stop: 30.045 behind surface 7, as printed in the patent.
- Numerical aperture at the object 0.02.
- Field: object heights up to 20.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.36 | 13 | 1.48749 / 70.2 |  |
| 2 | -67.71 | 4.5 | 1.62004 / 36.3 |  |
| 3 | -187 | 120 | air |  |
| 4 | 56.56 | 10 | 1.57099 / 50.8 |  |
| 5 | -82.5 | 6 | air |  |
| 6 | -58.278 | 3.8 | 1.57501 / 41.5 |  |
| 7 | 66.7 | 36.278 | air |  |
| 8 | -40 | 1.1 | 1.6485 / 53 |  |
| 9 | 14.003 | 3.5 | air |  |
| 10 | 31.65 | 2 | 1.58144 / 40.7 |  |
| 11 | 15.994 | 7.3 | 1.72916 / 54.7 |  |
| 12 | -26.978 | 14.2 | air |  |
| 13 | 58.74 | 2 | 1.60342 / 38 |  |
| 14 | 12.496 | 8.2 | 1.48749 / 70.2 |  |
| 15 | -25.654 | 35.445 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign | object at the distance above | -0.2 |  | 0.001 | printed | text before Table 3 |
| image | paraxial image behind the last surface | object at the distance above | 35.445 | mm | 0.06 | printed | text before Table 3 |
| f_front | focal length of the front group, surfaces 1 to 7 |  | 150.06 | mm | 0.3 | printed | text before Table 3 |
| f_rear | focal length of the rear group, surfaces 8 to 15 |  | 29.98 | mm | 0.06 | printed | text before Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is from the plots: "NA 0.1" on the side of the image, which is 0.02 at the object.
  The largest object height is from the table of the telecentric angles.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
