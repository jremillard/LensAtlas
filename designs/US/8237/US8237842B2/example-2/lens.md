# Wide-angle lens, 7 elements, 10 mm, f/2

- lens: US8237842B2/example-2
- source: US8237842B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 7 elements with spherical surfaces only. The focal length is 10 mm at
f/2, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.09584 | 5.2174 | 1.863679 / 40.806 | element 1 |
| 2 | 21.47854 | 12.95977 | air |  |
| 3 | 34.1216 | 4.34783 | 1.706687 / 50.346 | element 2 |
| 4 | 12.27371 | 9.04696 | air |  |
| 5 | 44.71569 | 12.17392 | 1.904013 / 17.984 | element 3 |
| 6 | -29.53316 | 5.2174 | 1.508839 / 64.199 | element 4 |
| 7 | 177.83059 | 0.43478 | air |  |
| 8 | infinity | 2.17392 | air | stop |
| 9 | -498.34767 | 4.34783 | 1.904013 / 17.984 | element 5 |
| 10 | 13.5304 | 13.52147 | 1.79993 / 46.57 | element 6 |
| 11 | -28.75281 | 0.86957 | air |  |
| 12 | 32.05316 | 8.69566 | 1.863679 / 40.806 | element 7 |
| 13 | 566.27068 | 19.68928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 75.0 deg | 12.5 | mm | 0.25 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
