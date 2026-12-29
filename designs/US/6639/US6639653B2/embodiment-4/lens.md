# Measuring lens, telecentric on both sides, 0.2x, version 4

- lens: US6639653B2/embodiment-4
- source: US6639653B2
- example: Embodiment 4 (Table 7), in text.md
- type: inspection lens
- elements: 10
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

- Object at a distance of 161.051 from surface 1.
- Stop: 26.03 behind surface 8, as printed in the patent.
- Numerical aperture at the object 0.02.
- Field: object heights up to 20.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.68 | 3 | 1.8061 / 33.3 |  |
| 2 | 51.315 | 12 | 1.62041 / 60.3 |  |
| 3 | -700 | 120 | air |  |
| 4 | 88.766 | 6 | 1.7433 / 49.2 |  |
| 5 | -33.937 | 2 | 1.59551 / 39.2 |  |
| 6 | -134.849 | 5 | air |  |
| 7 | -54 | 3 | 1.60738 / 56.8 |  |
| 8 | 81.51 | 32.583 | air |  |
| 9 | -12.159 | 1.2 | 1.54072 / 47.2 |  |
| 10 | 10.16 | 5 | 1.741 / 52.7 |  |
| 11 | -14.72 | 5 | air |  |
| 12 | -7.8 | 3 | 1.51823 / 59 |  |
| 13 | -14.259 | 11 | air |  |
| 14 | 44.09 | 2 | 1.7495 / 35 |  |
| 15 | 12.398 | 6.5 | 1.64 / 60.2 |  |
| 16 | -27.837 | 26.213 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign | object at the distance above | -0.2 |  | 0.001 | printed | text before Table 7 |
| image | paraxial image behind the last surface | object at the distance above | 26.213 | mm | 0.06 | printed | text before Table 7 |
| f_front | focal length of the front group, surfaces 1 to 8 |  | 150.01 | mm | 0.3 | printed | text before Table 7 |
| f_rear | focal length of the rear group, surfaces 9 to 16 |  | 30.01 | mm | 0.06 | printed | text before Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is from the plots: "NA 0.1" on the side of the image, which is 0.02 at the object.
  The largest object height is from the table of the telecentric angles.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
