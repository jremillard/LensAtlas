# Camera lens, 7 elements, 1 mm, f/5.5

- lens: US12541088B2/table-3
- source: US12541088B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.5
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.5, with
a half field of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2147 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1717 | air |  |
| 3 | 2.9606 | 0.2748 | 1.90043 / 37.37 | element 1 |
| 4 | 0.9059 | 0.249 | air |  |
| 5 | infinity | 0.4096 | 2.001 / 29.13 |  |
| 6 | infinity | 0.0142 | air |  |
| 7 | infinity | 0.5162 | 2.001 / 29.13 |  |
| 8 | infinity | 0.7051 | 2.001 / 29.13 |  |
| 9 | infinity | 0.5152 | 2.001 / 29.13 |  |
| 10 | infinity | 0.0301 | air | stop |
| 11 | infinity | 0.4894 | 2.00069 / 25.46 | element 2 |
| 12 | -3.3461 | 0.5238 | air |  |
| 13 | 1.6323 | 0.644 | 1.5168 / 64.2 | element 3 |
| 14 | -1.6323 | 0.3263 | 1.673 / 38.26 | element 4 |
| 15 | 1.9139 | 0.1631 | air |  |
| 16 | infinity | 0.7127 | 1.72916 / 54.68 | element 5 |
| 17 | -1.8272 | 0.0859 | air |  |
| 18 | 2.6042 | 0.7642 | 1.772 / 49.98 | element 6 |
| 19 | -2.6042 | 0.249 | 1.89286 / 20.36 | element 7 |
| 20 | infinity | 0.3664 | air |  |
| 21 | infinity | 1.6314 | 2.001 / 29.13 |  |
| 22 | infinity | -0.025222 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.16 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.28802). The patent means something else, or the number was misread.
