# Wide-angle lens, 7 elements, 1 mm, f/5.73

- lens: US12055702B2/example-4
- source: US12055702B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.73
- half_field_deg: 67.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.73, with
a half field of 67.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10.1 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.9417 | 0.4293 | 1.87627 / 40.37 | element 1 |
| 2 | 0.8527 | 0.367 | air |  |
| 3 | -8.8396 | 0.9832 | 1.83769 / 23.12 | element 2 |
| 4 | -1.3849 | 0.9971 | 1.92326 / 35.67 | element 3 |
| 5 | -2.0269 | 0.277 | air |  |
| 6 | infinity | 0.0485 | air | stop |
| 7 | -51.6758 | 0.8447 | 1.64553 / 59.22 | element 4 |
| 8 | -1.7311 | 0.5539 | 2.01162 / 26.37 | element 5 |
| 9 | -2.3964 | 0.1385 | air |  |
| 10 | 4.6969 | 0.3462 | 2.02196 / 25.69 | element 6 |
| 11 | 1.5388 | 1.2325 | 1.6094 / 63.17 | element 7 |
| 12 | -2.5645 | 0.427 | air |  |
| 13 | infinity | 3.0121 | 1.5592 / 53.92 | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00007 or the text next to it |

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
