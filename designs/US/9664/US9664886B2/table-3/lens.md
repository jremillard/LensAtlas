# Microscope tube lens, 7 elements, 180 mm

- lens: US9664886B2/table-3
- source: US9664886B2
- example: Table 3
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
| 1 | infinity | 162.0987 | air |  |
| 2 | 96.8617 | 8.2794 | 1.497 / 81.54 | element 1 |
| 3 | 697.1144 | 2.9741 | air |  |
| 4 | 41.59 | 14.0615 | 1.497 / 81.54 | element 2 |
| 5 | 283.4336 | 6 | 1.51633 / 64.14 | element 3 |
| 6 | 31.9707 | 20.3068 | air |  |
| 7 | -62.9229 | 8.0051 | 1.74951 / 35.33 | element 4 |
| 8 | -920.5505 | 7.7895 | 1.43875 / 94.93 | element 5 |
| 9 | -64.3308 | 14.6329 | air |  |
| 10 | -283.2239 | 5.8629 | 1.59522 / 67.74 | element 6 |
| 11 | -108.4929 | 0.1694 | air |  |
| 12 | 97.7459 | 15.286 | 1.85026 / 32.27 | element 7 |
| 13 | 136.8257 | 110.782381 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 110.782381 | mm | 0.443 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
