# Camera lens, 18 elements, 80 mm, f/4.61

- lens: US10254520B2/example-3
- source: US10254520B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 4.61
- half_field_deg: 14.97
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable power optical system, optical device,
and manufacturing method for variable power optical system". It has 18 elements with spherical
surfaces only. The focal length is 80 mm at f/4.61, with a half field of 14.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.97 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.908 | 6.26 | 1.755 / 52.34 | element 1 |
| 2 | -211.556 | 1 | 1.79504 / 28.69 | element 2 |
| 3 | 718.913 | 0.1 | air |  |
| 4 | 111.535 | 4.424 | 1.49782 / 82.57 | element 3 |
| 5 | 2560.718 | 2 | air |  |
| 6 | 674.846 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 39.092 | 3.227 | air |  |
| 8 | 60 | 2 | 1.6727 / 32.19 | element 5 |
| 9 | 29.083 | 5.961 | 1.902 / 25.26 | element 6 |
| 10 | 64.76 | 36.135 | air |  |
| 11 | 268.628 | 2.952 | 1.72916 / 54.61 | element 7 |
| 12 | -134.879 | 27.783 | air |  |
| 13 | infinity | 2.569 | air | stop |
| 14 | -34.187 | 7.22 | 1.61266 / 44.46 | element 8 |
| 15 | 56.785 | 1.572 | air |  |
| 16 | 120.185 | 3.59 | 1.51742 / 52.2 | element 9 |
| 17 | -35.826 | 5.647 | air |  |
| 18 | 103.298 | 1.378 | 1.804 / 46.6 | element 10 |
| 19 | 211.385 | 0.1 | air |  |
| 20 | 39.995 | 6.407 | 1.85026 / 32.35 | element 11 |
| 21 | 35.723 | 1.719 | air |  |
| 22 | 218.536 | 3.153 | 1.57957 / 53.74 | element 12 |
| 23 | -37.405 | 5.197 | air |  |
| 24 | -35.12 | 1 | 1.902 / 25.26 | element 13 |
| 25 | -69.299 | 0.1 | air |  |
| 26 | 60.453 | 4.946 | 1.49782 / 82.57 | element 14 |
| 27 | -48.385 | 8.437 | 1.80518 / 25.45 | element 15 |
| 28 | -44.915 | 10.165 | air |  |
| 29 | -139.3 | 1.261 | 1.7725 / 49.62 | element 16 |
| 30 | 32.746 | 5.296 | air |  |
| 31 | -64.074 | 2.623 | 1.84666 / 23.8 | element 17 |
| 32 | -46.215 | 13.092 | air |  |
| 33 | 37.231 | 2.934 | 1.66755 / 41.87 | element 18 |
| 34 | 46.426 | 45.019282 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 44.99 | mm | 0.18 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.97 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
