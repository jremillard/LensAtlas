# Measuring lens, telecentric on both sides, 0.2x

- lens: US6639653B2/embodiment-1
- source: US6639653B2
- example: Embodiment 1 (Table 1), in text.md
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

- Object at a distance of 150.021 from surface 1.
- Stop: 32.369 behind surface 8, as printed in the patent.
- Numerical aperture at the object 0.02.
- Field: object heights up to 20.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.891 | 12 | 1.48749 / 70.2 |  |
| 2 | -68.541 | 3 | 1.62004 / 36.3 |  |
| 3 | -192.006 | 120 | air |  |
| 4 | 62.481 | 7 | 1.6968 / 55.5 |  |
| 5 | -81.461 | 3 | 1.64769 / 33.8 |  |
| 6 | -112.691 | 5.9 | air |  |
| 7 | -72.237 | 2.5 | 1.65844 / 50.9 |  |
| 8 | 66.46 | 39.604 | air |  |
| 9 | -28.104 | 1.3 | 1.51742 / 52.4 |  |
| 10 | 14.468 | 4.1 | air |  |
| 11 | 35.034 | 1.5 | 1.59551 / 39.2 |  |
| 12 | 15.477 | 6.3 | 1.7432 / 49.3 |  |
| 13 | -32.728 | 13 | air |  |
| 14 | 41.016 | 2.4 | 1.6727 / 32.1 |  |
| 15 | 12.68 | 8.6 | 1.51633 / 64.1 |  |
| 16 | -30.622 | 33.17 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign | object at the distance above | -0.2 |  | 0.001 | printed | text before Table 1 |
| image | paraxial image behind the last surface | object at the distance above | 33.17 | mm | 0.06 | printed | text before Table 1 |
| f_front | focal length of the front group, surfaces 1 to 8 |  | 150.02 | mm | 0.3 | printed | text before Table 1 |
| f_rear | focal length of the rear group, surfaces 9 to 16 |  | 30.02 | mm | 0.06 | printed | text before Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is from the plots: "NA 0.1" on the side of the image, which is 0.02 at the object.
  The largest object height is from the table of the telecentric angles.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
