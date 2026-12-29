# Microscope tube lens, 8 elements, 180 mm

- lens: US9664886B2/table-4
- source: US9664886B2
- example: Table 4
- type: microscope tube lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Microscope tube lens, microscope
apparatus and image pickup optical system". It has 8 elements with spherical surfaces only. The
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
| 1 | infinity | 197.606 | air |  |
| 2 | 47.7341 | 11.1697 | 1.497 / 81.54 | element 1 |
| 3 | -103.5787 | 3.3443 | air |  |
| 4 | -95.8974 | 4.5224 | 1.6516 / 58.55 | element 2 |
| 5 | -4981.427 | 1.8525 | air |  |
| 6 | 84.0206 | 14.2254 | 1.497 / 81.54 | element 3 |
| 7 | 152.7909 | 6.2341 | 1.51633 / 64.14 | element 4 |
| 8 | 54.2161 | 21.4746 | air |  |
| 9 | -33.2007 | 7.938 | 1.83481 / 42.71 | element 5 |
| 10 | 141.3339 | 7.7303 | 1.43875 / 94.93 | element 6 |
| 11 | -43.4424 | 14.4918 | air |  |
| 12 | -3446.5792 | 5.7559 | 1.59522 / 67.74 | element 7 |
| 13 | -101.9063 | 0.4627 | air |  |
| 14 | 141.6394 | 12.183 | 1.85026 / 32.27 | element 8 |
| 15 | 978.5669 | 86.2206 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 86.2206 | mm | 0.345 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
