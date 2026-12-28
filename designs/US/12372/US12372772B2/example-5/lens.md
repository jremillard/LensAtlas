# Wide-angle lens, 6 elements, 0.886 mm, f/8.78

- lens: US12372772B2/example-5
- source: US12372772B2
- example: Example 5, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.886
- f_number: 8.78
- half_field_deg: 79.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope
and endoscope". It has 6 elements with spherical surfaces only. The focal length is 0.886 mm at
f/8.78, with a half field of 79.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 11.192 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299 / 40.78 | element 1 |
| 2 | 0.9622 | 0.3873 | air |  |
| 3 | infinity | 0.35 | 1.48749 / 70.24 |  |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0.3 | 1.88299 / 40.78 | element 2 |
| 6 | 1.0228 | 0.9356 | 1.68893 / 31.07 | element 3 |
| 7 | -1.5544 | 0.5732 | air |  |
| 8 | infinity | 0.035 | air | stop |
| 9 | infinity | 0.7723 | 1.43875 / 94.66 | element 4 |
| 10 | -1.0783 | 0.1 | air |  |
| 11 | -3.2415 | 0.647 | 1.59522 / 67.73 | element 5 |
| 12 | -0.6935 | 0.3 | 2.00069 / 25.46 | element 6 |
| 13 | -1.2093 | 0.3974 | air |  |
| 14 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 15 | infinity | 1.25 | 1.55919 / 53.9 |  |
| 16 | infinity | 0.4 | 1.47144 / 65.41 |  |
| 17 | infinity | 0.0142 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.886 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.221 | mm | 0.00888 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- The object surface is curved, with radius 11.192 at a distance of 11.192.
