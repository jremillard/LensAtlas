# Camera lens, 3 elements, 4.565 mm, f/2.22

- lens: US9257470B2/example-3
- source: US9257470B2
- example: Example 3, TABLE-US-00004 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.565
- f_number: 2.22
- half_field_deg: 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state imaging
device". It has 3 elements with spherical surfaces only. The focal length is 4.565 mm at f/2.22,
with a half field of 32.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5502 | 1.04433 | 1.52528 / 55.98 | element 1 |
| 2 | 7.2278 | 0.53487 | air |  |
| 3 | -1.77007 | 0.39136 | 1.61422 / 25.58 | element 2 |
| 4 | -3.83009 | 0.37033 | air |  |
| 5 | 2.89854 | 1.30455 | 1.52528 / 65.95 | element 3 |
| 6 | 3.70629 | 0.5254 | air |  |
| 7 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 8 | infinity | 0.3 | air |  |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.31088 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.565 | mm | 0.0183 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
