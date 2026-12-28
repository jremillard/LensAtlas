# Wide-angle lens, 6 elements, 10 mm, f/2

- lens: US8237842B2/example-4
- source: US8237842B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2
- half_field_deg: 74
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus
equipped therewith". It has 6 elements with spherical surfaces only. The focal length is 10 mm at
f/2, with a half field of 74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.26376 | 5.26332 | 1.772499 / 49.599 | element 1 |
| 2 | 15.90444 | 14.91274 | air |  |
| 3 | 63.02606 | 4.3861 | 1.5168 / 64.119 | element 2 |
| 4 | 13.16049 | 5.87737 | air |  |
| 5 | infinity | 0.92108 | air |  |
| 6 | 39.16568 | 15.13204 | 1.84666 / 23.778 | element 3 |
| 7 | -39.16568 | 0.43861 | air |  |
| 8 | infinity | 3.07027 | air | stop |
| 9 | -99.87062 | 4.3861 | 1.92286 / 18.897 | element 4 |
| 10 | 14.74168 | 13.72849 | 1.772499 / 49.599 | element 5 |
| 11 | -27.63638 | 0.87722 | air |  |
| 12 | 35.64934 | 8.7722 | 1.804 / 46.571 | element 6 |
| 13 | infinity | 20.91381 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 74.0 deg | 12.4652 | mm | 0.249 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
