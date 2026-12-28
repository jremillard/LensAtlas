# Camera lens, 10 elements, 85 mm, f/1.45

- lens: US8767319B2/example-2
- source: US8767319B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.45
- half_field_deg: 14.27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Inner-focus large-aperture
medium-telephoto lens system, imaging optical device, and digital appliance". It has 10 elements
with spherical surfaces only. The focal length is 85 mm at f/1.45, with a half field of 14.27
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.272 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.087 | 10.1 | 1.62299 / 58.1 | element 1 |
| 2 | 368.515 | 3.194 | air |  |
| 3 | 47.473 | 9 | 1.83481 / 42.7 | element 2 |
| 4 | 73.939 | 3.786 | air |  |
| 5 | 164.321 | 2.5 | 1.8061 / 33.3 | element 3 |
| 6 | 29.606 | 15.69 | air |  |
| 7 | 56.641 | 3.52 | 1.72916 / 54.7 | element 4 |
| 8 | 205.821 | 2.181 | air |  |
| 9 | infinity | 5.982 | air | stop |
| 10 | -38.67 | 1.2 | 1.68893 / 31.2 | element 5 |
| 11 | 68.753 | 5.446 | air |  |
| 12 | -137.34 | 3.11 | 1.8042 / 46.5 | element 6 |
| 13 | -55.396 | 0.15 | air |  |
| 14 | 77.865 | 8 | 1.7725 / 49.7 | element 7 |
| 15 | -58.203 | 2 | air |  |
| 16 | -58.256 | 3.3 | 1.90366 / 31.3 | element 8 |
| 17 | -36.511 | 1.2 | 1.62004 / 36.3 | element 9 |
| 18 | 55.467 | 2.612 | air |  |
| 19 | 93.747 | 5.53 | 1.83481 / 42.7 | element 10 |
| 20 | -83.109 | 41.131907 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 41.13 | mm | 0.165 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.272 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
