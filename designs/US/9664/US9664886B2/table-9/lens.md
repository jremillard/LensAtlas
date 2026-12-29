# Microscope tube lens, 7 elements, 180 mm

- lens: US9664886B2/table-9
- source: US9664886B2
- example: Table 9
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
| 2 | 108.373 | 44.1565 | 1.497 / 81.54 | element 1 |
| 3 | -420.1585 | 17.4045 | air |  |
| 4 | 37.7218 | 16.3353 | 1.497 / 81.54 | element 2 |
| 5 | -147.0718 | 7.2894 | 1.51633 / 64.14 | element 3 |
| 6 | 26.8628 | 24.5481 | air |  |
| 7 | -39.8089 | 12.9467 | 1.72047 / 34.71 | element 4 |
| 8 | 77.0609 | 27.5053 | 1.43875 / 94.93 | element 5 |
| 9 | -71.3383 | 1 | air |  |
| 10 | 196.7487 | 10.569 | 1.6968 / 55.53 | element 6 |
| 11 | -109.7848 | 8.7513 | air |  |
| 12 | -700 | 43.5824 | 1.85026 / 32.27 | element 7 |
| 13 | -152.7466 | 54.887315 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 54.887315 | mm | 0.22 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.07 on the side of the image.
- Field: the patent prints a field number of 30.
