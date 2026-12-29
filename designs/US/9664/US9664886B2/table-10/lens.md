# Microscope tube lens, 7 elements, 180 mm

- lens: US9664886B2/table-10
- source: US9664886B2
- example: Table 10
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
| 1 | infinity | 82.2 | air |  |
| 2 | 109.277 | 30 | 1.497 / 81.54 | element 1 |
| 3 | -257.1081 | 3.8857 | air |  |
| 4 | 48.498 | 25.5599 | 1.497 / 81.54 | element 2 |
| 5 | -52.4895 | 13.3563 | 1.51633 / 64.14 | element 3 |
| 6 | 26.6665 | 10.0652 | air |  |
| 7 | -53.2581 | 35 | 1.72047 / 34.71 | element 4 |
| 8 | 76.7859 | 31.0012 | 1.43875 / 94.93 | element 5 |
| 9 | -135.6727 | 4.8645 | air |  |
| 10 | 150.0768 | 10.8424 | 1.59522 / 67.74 | element 6 |
| 11 | -96.7851 | 1 | air |  |
| 12 | 115.4106 | 3.696 | 1.85026 / 32.27 | element 7 |
| 13 | 162.4912 | 79.5913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 79.5913 | mm | 0.318 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
