# Camera lens, 6 elements, 15.7 mm, f/2

- lens: US7787196B2/example-8
- source: US7787196B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.7
- f_number: 2
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 15.7 mm at f/2, with a half field of 13.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2 | 3.16 | 1.834 / 37.2 | element 1 |
| 2 | 19.38 | 0.3 | air |  |
| 3 | infinity | 0.5 | air | stop |
| 4 | -13.91 | 0.61 | 1.6727 / 32.1 | element 2 |
| 5 | 6.09 | 3.87 | 1.713 / 53.9 | element 3 |
| 6 | -13.01 | 0.23 | air |  |
| 7 | 20.77 | 3 | 1.8348 / 42.7 | element 4 |
| 8 | 341.18 | 1.62 | air |  |
| 9 | -5.07 | 1.81 | 1.8467 / 23.8 | element 5 |
| 10 | -9.62 | 1.76 | 1.5168 / 64.2 | element 6 |
| 11 | -9.26 | 2.38 | air |  |
| 12 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7 | mm | 0.0628 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 4.01685): printed Bf 3.98 matches the table spaces (3.97);
  paraxial focus of the rounded data is 4.017.
