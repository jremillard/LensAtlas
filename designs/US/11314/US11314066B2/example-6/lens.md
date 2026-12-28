# Camera lens, 16 elements, 72.1 mm, f/4.74

- lens: US11314066B2/example-6
- source: US11314066B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.1
- f_number: 4.74
- half_field_deg: 17.16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 16 elements with
spherical surfaces only. The focal length is 72.1 mm at f/4.74, with a half field of 17.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 829.7998 | 3.542 | 1.48749 / 70.32 | element 1 |
| 2 | -352.7135 | 0.2 | air |  |
| 3 | 102.392 | 1.7 | 1.6727 / 32.18 | element 2 |
| 4 | 65.2892 | 8.627 | 1.497 / 81.73 | element 3 |
| 5 | -4480.397 | 2 | air |  |
| 6 | -331.7733 | 1 | 1.7725 / 49.62 | element 4 |
| 7 | 47.4606 | 2.12 | air |  |
| 8 | 45.4437 | 2.785 | 1.80518 / 25.45 | element 5 |
| 9 | 90.1171 | 3.854 | air |  |
| 10 | -70.4901 | 1 | 1.67003 / 47.14 | element 6 |
| 11 | 34.7167 | 3.536 | 1.7552 / 27.57 | element 7 |
| 12 | 116.6754 | 43.058 | air |  |
| 13 | 100.8918 | 3.65 | 1.8061 / 40.97 | element 8 |
| 14 | -72.8434 | 0.2 | air |  |
| 15 | 48.3355 | 4.843 | 1.497 / 81.73 | element 9 |
| 16 | -53.3052 | 1.443 | 1.85026 / 32.35 | element 10 |
| 17 | 226.4472 | 1.323 | air |  |
| 18 | infinity | 21.601 | air | stop |
| 19 | 56.3197 | 4.471 | 1.5168 / 63.88 | element 11 |
| 20 | -38.8956 | 1 | 1.801 / 34.92 | element 12 |
| 21 | -92.0195 | 2 | air |  |
| 22 | 513.7755 | 3.255 | 1.85026 / 32.35 | element 13 |
| 23 | 39.1334 | 11.246 | air |  |
| 24 | -52.5225 | 4.182 | 1.71736 / 29.57 | element 14 |
| 25 | -30.1949 | 16.489 | air |  |
| 26 | -25.8031 | 1.873 | 1.816 / 46.59 | element 15 |
| 27 | -90.1071 | 0.2 | air |  |
| 28 | 139.7088 | 3.802 | 1.79504 / 28.69 | element 16 |
| 29 | -94.4559 | 38.321289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.1 | mm | 0.288 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.32 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.16 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
