# Telephoto lens, 17 elements, 784 mm, f/5.8

- lens: US10746974B2/embodiment-6
- source: US10746974B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 784
- f_number: 5.8
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 784 mm at
f/5.8, with a half field of 1.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.003 | 14.48 | 1.53775 / 74.7 | element 1 |
| 2 | -3450.162 | 138.02 | air |  |
| 3 | 113.049 | 13.26 | 1.437 / 95.1 | element 2 |
| 4 | -327.029 | 0.22 | air |  |
| 5 | -301.122 | 1.5 | 1.834 / 37.34 | element 3 |
| 6 | 130.462 | 0.64 | air |  |
| 7 | 88.571 | 10.07 | 1.437 / 95.1 | element 4 |
| 8 | 498.274 | 42.23 | air |  |
| 9 | 84.302 | 3.64 | 1.89286 / 20.36 | element 5 |
| 10 | 128.304 | 0.5 | air |  |
| 11 | 94.662 | 2 | 1.7725 / 49.6 | element 6 |
| 12 | 43.939 | 8.71 | 1.43387 / 95.1 | element 7 |
| 13 | 131.943 | 12.59 | air |  |
| 14 | infinity | 9.83 | air | stop |
| 15 | 1362.772 | 1.5 | 1.60311 / 60.64 | element 8 |
| 16 | 85.457 | 42.15 | air |  |
| 17 | 132.671 | 1.2 | 1.89286 / 20.36 | element 9 |
| 18 | 34.498 | 6.06 | 1.6398 / 34.46 | element 10 |
| 19 | -136.656 | 1 | air |  |
| 20 | 76.687 | 4.33 | 1.76182 / 26.52 | element 11 |
| 21 | -71.885 | 1.2 | 1.72916 / 54.68 | element 12 |
| 22 | 40.105 | 4.02 | air |  |
| 23 | -77.013 | 1.2 | 1.76385 / 48.51 | element 13 |
| 24 | 273.973 | 6.94 | air |  |
| 25 | 52.952 | 3.83 | 1.6727 / 32.1 | element 14 |
| 26 | -282.362 | 55.89 | air |  |
| 27 | -45.375 | 1.2 | 1.43875 / 94.66 | element 15 |
| 28 | 46.056 | 8.45 | 1.59551 / 39.24 | element 16 |
| 29 | -30.267 | 1.3 | 1.92286 / 20.88 | element 17 |
| 30 | -67.314 | 5.68 | air |  |
| 31 | infinity | 2.2 | 1.51633 / 64.14 |  |
| 32 | infinity | 77.45 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 784 | mm | 3.14 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 84.58 | mm | 0.392 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.58 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
