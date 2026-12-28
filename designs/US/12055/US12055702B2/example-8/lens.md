# Wide-angle lens, 7 elements, 1 mm, f/5.77

- lens: US12055702B2/example-8
- source: US12055702B2
- example: Example 8, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.77
- half_field_deg: 68.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.77, with
a half field of 68.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.295 | 0.4952 | 1.73921 / 54.08 | element 1 |
| 2 | 0.7512 | 0.4815 | air |  |
| 3 | 17.3603 | 0.619 | 2.00001 / 23.92 | element 2 |
| 4 | 1.7195 | 1.1143 | 1.63 / 35 | element 3 |
| 5 | -1.3756 | 0.2063 | air |  |
| 6 | infinity | 0.0481 | air | stop |
| 7 | -9.3206 | 0.7016 | 2.00001 / 15 | element 4 |
| 8 | -2.3136 | 0.8254 | 2.05001 / 20.9 | element 5 |
| 9 | -3.2882 | 0.1376 | air |  |
| 10 | 3.9395 | 0.3439 | 2.05 / 12.5 | element 6 |
| 11 | 1.6879 | 1.0455 | 1.5925 / 65.77 | element 7 |
| 12 | -3.0623 | 0.43 | air |  |
| 13 | infinity | 2.992 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.26 | mm | 0.00904 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
- Object distance 10.0 is the one given with the aberration diagrams; the table spacing to the image
  plane belongs to it. The printed Bf is the back focus for an object at infinity.
