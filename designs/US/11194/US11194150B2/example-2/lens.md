# Wide-angle lens, 5 elements, 0.717 mm, f/4.85

- lens: US11194150B2/example-2
- source: US11194150B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.717
- f_number: 4.85
- half_field_deg: 67
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 0.717 mm at f/4.85,
with a half field of 67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 8 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4124 | 1.88299 / 40.78 | element 1 |
| 2 | 0.5 | 0.2376 | air |  |
| 3 | infinity | 0.4769 | 2.001 / 29.13 |  |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.667 | 1.6393 / 44.87 | element 2 |
| 7 | -0.832 | 0.2015 | air |  |
| 8 | 10.216 | 0.5143 | 1.43875 / 94.66 | element 3 |
| 9 | -1.304 | 0.2313 | air |  |
| 10 | 3.125 | 0.7137 | 1.497 / 81.54 | element 4 |
| 11 | -0.953 | 0.25 | 1.92286 / 18.9 | element 5 |
| 12 | -2.382 | 0.4326 | air |  |
| 13 | infinity | 0.7 | 2.001 / 29.13 |  |
| 14 | infinity | 0.35 | 1.51633 / 64.06 |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.717 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.952 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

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
