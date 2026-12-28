# Camera lens, 10 elements, 85 mm, f/1.43

- lens: US8767319B2/example-4
- source: US8767319B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Inner-focus large-aperture
medium-telephoto lens system, imaging optical device, and digital appliance". It has 10 elements
with spherical surfaces only. The focal length is 85 mm at f/1.43, with a half field of 14.42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.418 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.198 | 10.315 | 1.834 / 37.4 | element 1 |
| 2 | 327.344 | 0.15 | air |  |
| 3 | 41.681 | 8.179 | 1.90366 / 31.3 | element 2 |
| 4 | 68.701 | 2.081 | air |  |
| 5 | 113.319 | 3.181 | 1.84666 / 23.8 | element 3 |
| 6 | 28.999 | 8.083 | air |  |
| 7 | 113.963 | 2 | 1.84666 / 23.8 | element 4 |
| 8 | 48.226 | 12.462 | air |  |
| 9 | 59.704 | 4.038 | 1.8042 / 46.5 | element 5 |
| 10 | -581.028 | 3.379 | air |  |
| 11 | -53.503 | 1.25 | 1.7552 / 27.5 | element 6 |
| 12 | 108.784 | 2.972 | air |  |
| 13 | infinity | 5.557 | air | stop |
| 14 | -119.44 | 2.052 | 1.8042 / 46.5 | element 7 |
| 15 | -64.727 | 0.65 | air |  |
| 16 | 76.704 | 7.612 | 1.83481 / 42.7 | element 8 |
| 17 | -105.687 | 2.52 | air |  |
| 18 | -80.068 | 2.164 | 1.58144 / 40.9 | element 9 |
| 19 | 54.853 | 3.385 | air |  |
| 20 | 120.062 | 8.399 | 1.83481 / 42.7 | element 10 |
| 21 | -72.076 | 39.349115 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.35 | mm | 0.157 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.418 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
