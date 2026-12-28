# Wide-angle lens, 7 elements, 1 mm, f/5.64

- lens: US12055702B2/example-2
- source: US12055702B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.64
- half_field_deg: 68.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.64, with
a half field of 68.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.415 | 1.883 / 40.95 | element 1 |
| 2 | 0.8911 | 0.3458 | air |  |
| 3 | infinity | 1.0097 | 1.80518 / 25.46 | element 2 |
| 4 | -1.6782 | 0.7746 | 1.95375 / 32.32 | element 3 |
| 5 | -2.0321 | 0.2213 | air |  |
| 6 | infinity | 0.0484 | air | stop |
| 7 | infinity | 0.4841 | 2.001 / 29.13 | element 4 |
| 8 | 1.6782 | 1.1204 | 1.64769 / 33.79 | element 5 |
| 9 | -1.6782 | 0.166 | air |  |
| 10 | infinity | 0.3596 | 1.92286 / 20.88 | element 6 |
| 11 | 2.2972 | 0.8714 | 1.6968 / 55.53 | element 7 |
| 12 | -2.2972 | 0.6128 | air |  |
| 13 | infinity | 3.0085 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.45 | mm | 0.0098 | printed | TABLE-US-00003 or the text next to it |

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
