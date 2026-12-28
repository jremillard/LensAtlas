# Wide-angle lens, 6 elements, 1 mm, f/7.18

- lens: US9645383B2/table-1
- source: US9645383B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.18
- half_field_deg: 82.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/7.18, with
a half field of 82.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.0305 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.90217 | 0.4677 | 1.88299 / 40.78 | element 1 |
| 2 | 1.23352 | 0.7666 | air |  |
| 3 | -4.26411 | 0.4209 | 2.001 / 29.13 | element 2 |
| 4 | 0.90965 | 1.2954 | 1.80809 / 22.76 | element 3 |
| 5 | -3.34394 | 0.6461 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | infinity | 0.8817 | 1.48749 / 70.24 | element 4 |
| 8 | -1.52465 | 0.1169 | air |  |
| 9 | infinity | 1.0267 | 1.59522 / 67.73 | element 5 |
| 10 | -0.97278 | 0.4092 | 1.84666 / 23.78 | element 6 |
| 11 | -1.86372 | 0.4553 | air |  |
| 12 | infinity | 3.5076 | 1.55919 / 53.9 |  |
| 13 | infinity | 0.3508 | 1.51633 / 64.06 |  |
| 14 | infinity | 0.0584 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.928 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- **Doubtful value** `bf` (calculated 2.94446): printed Bf 2.928 vs 2.944 for infinity from the
  rounded table.
