# Camera lens, 10 elements, 85 mm, f/1.45

- lens: US8767319B2/example-1
- source: US8767319B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.45
- half_field_deg: 14.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Inner-focus large-aperture
medium-telephoto lens system, imaging optical device, and digital appliance". It has 10 elements
with spherical surfaces only. The focal length is 85 mm at f/1.45, with a half field of 14.33
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.333 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.231 | 9.43 | 1.62041 / 60.3 | element 1 |
| 2 | 281.169 | 0.3 | air |  |
| 3 | 39.221 | 9.64 | 1.804 / 46.6 | element 2 |
| 4 | 54.944 | 3.708 | air |  |
| 5 | 72.063 | 2.09 | 1.8061 / 33.3 | element 3 |
| 6 | 26.207 | 17.306 | air |  |
| 7 | 55.974 | 2.31 | 1.83481 / 42.7 | element 4 |
| 8 | 105.851 | 2.814 | air |  |
| 9 | infinity | 5.935 | air | stop |
| 10 | -40.001 | 1.2 | 1.69895 / 30.1 | element 5 |
| 11 | 67.072 | 5.137 | air |  |
| 12 | -426.237 | 3.07 | 1.883 / 40.8 | element 6 |
| 13 | -71.448 | 0.15 | air |  |
| 14 | 71.673 | 6.873 | 1.72916 / 54.7 | element 7 |
| 15 | -58.34 | 1.7 | air |  |
| 16 | -66.6 | 3.7 | 1.90366 / 31.3 | element 8 |
| 17 | -37.963 | 1.69 | 1.64769 / 33.8 | element 9 |
| 18 | 51.067 | 2.267 | air |  |
| 19 | 85.957 | 6 | 1.834 / 37.2 | element 10 |
| 20 | -85.957 | 41.049867 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 41.05 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.333 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
