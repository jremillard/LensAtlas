# Wide-angle lens, 5 elements, 1.92 mm, f/2

- lens: US7684127B2/example-4
- source: US7684127B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2
- half_field_deg: 78.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and imaging device". It has 5
elements with spherical surfaces only. The focal length is 1.92 mm at f/2, with a half field of 78.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.39 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 4.45 | 1.69 | air |  |
| 3 | 7.5 | 0.8 | 1.8348 / 42.7 | element 2 |
| 4 | 2.85 | 5.32 | air |  |
| 5 | 8.54 | 2.47 | 1.7999 / 29.8 | element 3 |
| 6 | -11.84 | 1 | air |  |
| 7 | infinity | 1.47 | air | stop |
| 8 | 5.76 | 2.05 | 1.713 / 53.9 | element 4 |
| 9 | -2.6 | 0.8 | 1.9229 / 18.9 | element 5 |
| 10 | -9.45 | 3.21 | air |  |
| 11 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 78.8 deg | 2.34 | mm | 0.0468 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
