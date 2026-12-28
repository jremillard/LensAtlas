# Wide-angle lens, 5 elements, 0.679 mm, f/4.02

- lens: US11194150B2/example-5
- source: US11194150B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.679
- f_number: 4.02
- half_field_deg: 67.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 0.679 mm at f/4.02,
with a half field of 67.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3732 | 1.883 / 40.76 | element 1 |
| 2 | 0.58 | 0.493 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 16.397 | 1.0456 | 1.834 / 37.17 | element 2 |
| 5 | -1.304 | 0.1 | air |  |
| 6 | -10.425 | 0.4543 | 1.6516 / 58.54 | element 3 |
| 7 | -1.382 | 0.1 | air |  |
| 8 | 2.087 | 0.7079 | 1.497 / 81.54 | element 4 |
| 9 | -0.953 | 0.25 | 1.95906 / 17.47 | element 5 |
| 10 | -3.342 | 0.4343 | air |  |
| 11 | infinity | 0.7 | 2.001 / 29.13 |  |
| 12 | infinity | 0.35 | 1.51633 / 64.06 |  |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.679 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.96 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The lens data are for an object 8 mm from the first surface, with the image at the printed spacing
  of 0.0000 behind the last plate; the printed Bf is the back focus in air for a distant object.
