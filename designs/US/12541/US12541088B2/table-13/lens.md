# Camera lens, 7 elements, 1 mm, f/5.48

- lens: US12541088B2/table-13
- source: US12541088B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.48
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.48, with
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
| 3 | 3.637 | 0.2392 | 2.0509 / 26.94 | element 1 |
| 4 | 1.0039 | 0.2136 | air |  |
| 5 | infinity | 0.4075 | 2.001 / 29.13 |  |
| 6 | infinity | 0.0142 | air |  |
| 7 | infinity | 0.5136 | 2.001 / 29.13 |  |
| 8 | infinity | 0.7016 | 2.001 / 29.13 |  |
| 9 | infinity | 0.5126 | 2.001 / 29.13 |  |
| 10 | infinity | 0.0299 | air | stop |
| 11 | 24.3553 | 0.4955 | 2.1042 / 17.02 | element 2 |
| 12 | -3.8839 | 0.4272 | air |  |
| 13 | 2.3785 | 0.8202 | 1.804 / 46.53 | element 3 |
| 14 | -2.3785 | 0.2891 | 1.89286 / 20.36 | element 4 |
| 15 | 1.9044 | 0.1196 | air |  |
| 16 | -85.572 | 0.6408 | 1.90043 / 37.37 | element 5 |
| 17 | -1.8181 | 0.0854 | air |  |
| 18 | infinity | 0.2648 | 1.72825 / 28.46 | element 6 |
| 19 | 1.7045 | 0.6835 | 1.804 / 46.53 | element 7 |
| 20 | -4.2735 | 0.3445 | air |  |
| 21 | infinity | 1.6233 | 1.55919 / 53.9 |  |
| 22 | infinity | -0.025324 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.36 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
