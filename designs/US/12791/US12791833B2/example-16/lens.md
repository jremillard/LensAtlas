# Camera lens, 11 elements, 8.23 mm, f/5.61

- lens: US12791833B2/example-16
- source: US12791833B2
- example: Example 16, TABLE-US-00034 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 5.61
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.23 mm at f/5.61, with a half field
of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1392 | 1.0946 | 1.80809 / 22.76 | element 1 |
| 2 | 5.8451 | 1.6121 | air |  |
| 3 | 25.5645 | 0.9998 | 1.79952 / 42.22 | element 2 |
| 4 | 8.9891 | 1.3383 | air |  |
| 5 | 77.8199 | 1.0098 | 1.52841 / 76.45 | element 3 |
| 6 | 7.2538 | 3.4655 | 1.834 / 37.17 | element 4 |
| 7 | -14.3186 | 0.0998 | air |  |
| 8 | 7.689 | 1.0002 | 1.52841 / 76.45 | element 5 |
| 9 | 3.3304 | 0.9741 | air |  |
| 10 | 5.7444 | 1.7813 | 1.7936 / 37.09 | element 6 |
| 11 | 7.5207 | 1.2303 | air |  |
| 12 | infinity | 0.5001 | air | stop |
| 13 | -116.1415 | 2.6039 | 1.6993 / 51.11 | element 7 |
| 14 | -5.8103 | 0.1002 | air |  |
| 15 | 42.3949 | 0.9998 | 1.80809 / 22.76 | element 8 |
| 16 | 8.2156 | 2.0866 | air |  |
| 17 | 17.0968 | 4.1715 | 1.552 / 70.7 | element 9 |
| 18 | -6.8527 | 0.7498 | 2.001 / 29.14 | element 10 |
| 19 | -12.1684 | 1.7717 | air |  |
| 20 | -179.4528 | 2.4181 | 1.6993 / 51.11 | element 11 |
| 21 | -19.4776 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.4015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00034 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.39 | mm | 0.0336 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
