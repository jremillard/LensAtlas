# Wide-angle lens, 7 elements, 1 mm, f/5.71

- lens: US12055702B2/example-5
- source: US12055702B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.71
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.71, with
a half field of 67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4292 | 2.001 / 29.13 | element 1 |
| 2 | 0.8666 | 0.3461 | air |  |
| 3 | 10.1771 | 0.4646 | 1.99999 / 21.5 | element 2 |
| 4 | 2.0746 | 0.8445 | 1.94779 / 17.61 | element 3 |
| 5 | -1.7349 | 0.2769 | air |  |
| 6 | infinity | 0.0762 | air | stop |
| 7 | -13.8444 | 0.4154 | 2.05001 / 20.9 | element 4 |
| 8 | 1.7307 | 1.0522 | 1.50688 / 78.94 | element 5 |
| 9 | -1.2452 | 0.1384 | air |  |
| 10 | 16.3244 | 0.8445 | 1.92967 / 35.03 | element 6 |
| 11 | -1.7307 | 0.3461 | 2.05001 / 20.9 | element 7 |
| 12 | -3.4853 | 0.4462 | air |  |
| 13 | infinity | 3.0114 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: number of surfaces,
  object distance.
- Object distance 10.1 is the one given with the aberration diagrams; the table spacing to the image
  plane belongs to it. The printed Bf is the back focus for an object at infinity.
