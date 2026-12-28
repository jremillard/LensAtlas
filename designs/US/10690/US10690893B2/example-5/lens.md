# Camera lens, 6 elements, 11.792 mm, f/2.93

- lens: US10690893B2/example-5
- source: US10690893B2
- example: Example 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.792
- f_number: 2.93
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 11.792 mm at f/2.93, with a half field of
27.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.89012 | 3.963 | 1.74973 / 53.03 | element 1 |
| 2 | 5.98656 | 7.215 | air |  |
| 3 | -15.44849 | 2.754 | 1.85 / 22.5 | element 2 |
| 4 | 14.52154 | 3.464 | 1.85 / 30.08 | element 3 |
| 5 | -11.20047 | 3.727 | air |  |
| 6 | infinity | 8.066 | air | stop |
| 7 | 254.13045 | 6.176 | 1.59522 / 67.73 | element 4 |
| 8 | -26.22255 | 11.914 | air |  |
| 9 | 31.53699 | 4.2 | 1.7674 / 51.26 | element 5 |
| 10 | -15.72009 | 0.54 | air |  |
| 11 | -14.06175 | 1 | 1.95906 / 17.47 | element 6 |
| 12 | -34.20829 | 5 | air |  |
| 13 | infinity | 1 | 1.51633 / 64.14 |  |
| 14 | infinity | 5.36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.792 | mm | 0.0472 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.02 | mm | 0.0441 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
