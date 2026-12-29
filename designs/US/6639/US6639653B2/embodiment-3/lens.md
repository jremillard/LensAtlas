# Measuring lens, telecentric on both sides, 0.2x, version 3

- lens: US6639653B2/embodiment-3
- source: US6639653B2
- example: Embodiment 3 (Table 5), in text.md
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

- Object at a distance of 159.623 from surface 1.
- Stop: 25.97 behind surface 8, as printed in the patent.
- Numerical aperture at the object 0.02.
- Field: object heights up to 20.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.262 | 3 | 1.8061 / 33.3 |  |
| 2 | 51.5 | 12 | 1.62041 / 60.3 |  |
| 3 | -840 | 120 | air |  |
| 4 | 87.985 | 6 | 1.7433 / 49.2 |  |
| 5 | -34.9 | 2 | 1.59551 / 39.2 |  |
| 6 | -137 | 5 | air |  |
| 7 | -52.483 | 3 | 1.60738 / 56.8 |  |
| 8 | 88 | 33.257 | air |  |
| 9 | -27.856 | 1.2 | 1.51742 / 52.2 |  |
| 10 | 14.66 | 4.1 | air |  |
| 11 | 35.285 | 1.5 | 1.59551 / 39.2 |  |
| 12 | 15.64 | 6.3 | 1.7433 / 49.2 |  |
| 13 | -32.822 | 13 | air |  |
| 14 | 41.019 | 2.5 | 1.6727 / 32.2 |  |
| 15 | 12.67 | 8.6 | 1.5168 / 64.2 |  |
| 16 | -30.5 | 33.175 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign | object at the distance above | -0.2 |  | 0.001 | printed | text before Table 5 |
| image | paraxial image behind the last surface | object at the distance above | 33.175 | mm | 0.06 | printed | text before Table 5 |
| f_front | focal length of the front group, surfaces 1 to 8 |  | 150 | mm | 0.3 | printed | text before Table 5 |
| f_rear | focal length of the rear group, surfaces 9 to 16 |  | 30.06 | mm | 0.06 | printed | text before Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is from the plots: "NA 0.1" on the side of the image, which is 0.02 at the object.
  The largest object height is from the table of the telecentric angles.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
