# Camera lens, 8 elements, 1 mm, f/5.52

- lens: US12541088B2/table-21
- source: US12541088B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.52
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/5.52, with
a half field of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2136 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1709 | air |  |
| 3 | 2.946 | 0.2734 | 1.90043 / 37.37 | element 1 |
| 4 | 0.9014 | 0.2478 | air |  |
| 5 | infinity | 0.4075 | 2.001 / 29.13 |  |
| 6 | infinity | 0.0142 | air |  |
| 7 | infinity | 0.5136 | 2.001 / 29.13 |  |
| 8 | infinity | 0.7016 | 2.001 / 29.13 |  |
| 9 | infinity | 0.5126 | 2.001 / 29.13 |  |
| 10 | infinity | 0.0299 | air | stop |
| 11 | infinity | 0.4956 | 2.00069 / 25.46 | element 2 |
| 12 | -3.3296 | 0.487 | air |  |
| 13 | 1.6242 | 0.6066 | 1.5168 / 64.2 | element 3 |
| 14 | -1.6242 | 0.2563 | 1.673 / 38.26 | element 4 |
| 15 | 1.9045 | 0.1623 | air |  |
| 16 | -8.262 | 0.5554 | 1.75914 / 52.09 | element 5 |
| 17 | -1.068 | 0.2563 | 1.72916 / 43.22 | element 6 |
| 18 | -1.7399 | 0.0854 | air |  |
| 19 | 2.5914 | 0.9483 | 1.772 / 49.98 | element 7 |
| 20 | -2.5914 | 0.2734 | 1.89286 / 20.36 | element 8 |
| 21 | infinity | 0.3652 | air |  |
| 22 | infinity | 1.6234 | 2.001 / 29.13 |  |
| 23 | infinity | -0.02536 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.15 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.29557). The patent means something else, or the number was misread.
