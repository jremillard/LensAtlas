# Microscope tube lens, 7 elements, 180 mm

- lens: US9664886B2/table-8
- source: US9664886B2
- example: Table 8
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
| 1 | infinity | 162.2 | air |  |
| 2 | 89.9591 | 23.7981 | 1.497 / 81.54 | element 1 |
| 3 | 158.2414 | 1 | air |  |
| 4 | 50.3216 | 18.0151 | 1.497 / 81.54 | element 2 |
| 5 | -95.0291 | 23.0142 | 1.51633 / 64.14 | element 3 |
| 6 | 32.3459 | 10.4065 | air |  |
| 7 | -49.5543 | 6.4182 | 1.72047 / 34.71 | element 4 |
| 8 | 99.1751 | 5.5 | 1.43875 / 94.93 | element 5 |
| 9 | -93.5214 | 1 | air |  |
| 10 | -132.5229 | 4.246 | 1.59522 / 67.74 | element 6 |
| 11 | -51.027 | 1 | air |  |
| 12 | 65.2304 | 20.0785 | 1.85026 / 32.27 | element 7 |
| 13 | 180.1594 | 101.935897 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 101.935897 | mm | 0.408 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
