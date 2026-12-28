# Wide-angle lens, 7 elements, 1 mm, f/5.76

- lens: US12055702B2/example-7
- source: US12055702B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.76
- half_field_deg: 67.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.76, with
a half field of 67.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.7 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3324 | 1.72574 / 55.21 | element 1 |
| 2 | 0.8693 | 0.3524 | air |  |
| 3 | 6.9422 | 0.4255 | 2 / 28 | element 2 |
| 4 | 1.2088 | 0.9839 | 1.79711 / 25.14 | element 3 |
| 5 | -10.494 | 0.2792 | air |  |
| 6 | infinity | 0.113 | air | stop |
| 7 | -10.2233 | 0.9573 | 1.77521 / 50.48 | element 4 |
| 8 | -1.3297 | 0.3058 | 1.42 / 70 | element 5 |
| 9 | -1.8995 | 0.133 | air |  |
| 10 | 3.5391 | 0.8244 | 1.6284 / 60.25 | element 6 |
| 11 | -1.6416 | 0.3058 | 1.99999 / 19.62 | element 7 |
| 12 | -3.5769 | 0.4243 | air |  |
| 13 | infinity | 2.892 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
- Object distance 9.7 is the one given with the aberration diagrams; the table spacing to the image
  plane belongs to it. The printed Bf is the back focus for an object at infinity.
