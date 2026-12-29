# Microscope tube lens, 7 elements, 180 mm

- lens: US9664886B2/table-5
- source: US9664886B2
- example: Table 5
- type: microscope tube lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Microscope tube lens, microscope
apparatus and image pickup optical system". It has 7 elements with spherical surfaces only. The
focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 25.2.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 222.2 | air |  |
| 2 | 117.8297 | 9.5763 | 1.43875 / 94.93 | element 1 |
| 3 | -49640 | 3.6719 | air |  |
| 4 | 59.5431 | 13.9171 | 1.618 / 63.33 | element 2 |
| 5 | 233.3093 | 6 | 1.51633 / 64.14 | element 3 |
| 6 | 42.9641 | 21.3163 | air |  |
| 7 | -78.9796 | 8.1503 | 1.72047 / 34.71 | element 4 |
| 8 | -2823.7449 | 7.9336 | 1.43875 / 94.93 | element 5 |
| 9 | -65.9063 | 14.9811 | air |  |
| 10 | -282.8478 | 6.0675 | 1.497 / 81.54 | element 6 |
| 11 | -161.8049 | 0.7369 | air |  |
| 12 | 152.7821 | 28.6118 | 1.83481 / 42.71 | element 7 |
| 13 | 328.6289 | 105.075038 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 105.075038 | mm | 0.42 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
