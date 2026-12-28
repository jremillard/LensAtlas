# Wide-angle lens, 7 elements, 1 mm, f/5.73

- lens: US12055702B2/example-6
- source: US12055702B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.73
- half_field_deg: 65.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.73, with
a half field of 65.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4293 | 2.0509 / 26.94 | element 1 |
| 2 | 0.8651 | 0.3462 | air |  |
| 3 | -63.6381 | 0.4847 | 2.00001 / 27.35 | element 2 |
| 4 | 3.1984 | 1.0108 | 2 / 20.69 | element 3 |
| 5 | -1.7738 | 0.277 | air |  |
| 6 | infinity | 0.0485 | air | stop |
| 7 | -13.847 | 0.4154 | 1.83613 / 33.79 | element 4 |
| 8 | 1.6626 | 0.9831 | 1.57676 / 68.19 | element 5 |
| 9 | -1.6291 | 0.1385 | air |  |
| 10 | 12.6805 | 0.3462 | 2.02973 / 25.03 | element 6 |
| 11 | 1.7169 | 0.8446 | 1.71702 / 55.65 | element 7 |
| 12 | -2.2287 | 0.4402 | air |  |
| 13 | infinity | 3.0118 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00011 or the text next to it |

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
