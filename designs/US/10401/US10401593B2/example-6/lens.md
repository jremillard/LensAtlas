# Camera lens, 9 elements, 16.431 mm, f/1.84

- lens: US10401593B2/example-6
- source: US10401593B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.431
- f_number: 1.84
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 16.431 mm at f/1.84, with a half field of
19.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.97894 | 2.625 | 1.755 / 52.32 | element 1 |
| 2 | 12.82399 | 2.754 | air |  |
| 3 | infinity | 2.3 | 1.51742 / 52.43 | element 2 |
| 4 | 13.39073 | 5.269 | air |  |
| 5 | 25.27066 | 4.5 | 1.816 / 46.62 | element 3 |
| 6 | -14.39894 | 2.46 | 1.57489 / 40.96 | element 4 |
| 7 | -108.94931 | 8.5 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 11.65838 | 3.9 | 1.83189 / 44.81 | element 5 |
| 10 | 49.28826 | 0.5 | air |  |
| 11 | infinity | 1 | 1.69953 / 30.03 | element 6 |
| 12 | 9.32185 | 1.95 | air |  |
| 13 | infinity | 5.055 | 1.72095 / 55.45 | element 7 |
| 14 | -8.1 | 1.838 | 2.00069 / 25.46 | element 8 |
| 15 | -18.31879 | 1.147 | air |  |
| 16 | 59.37308 | 2.3 | 1.95375 / 32.32 | element 9 |
| 17 | -59.37308 | 5 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.2 |  |
| 19 | infinity | 8.175 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.431 | mm | 0.0657 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
