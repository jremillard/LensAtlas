# Camera lens, 11 elements, 8.23 mm, f/5.61

- lens: US12791833B2/example-17
- source: US12791833B2
- example: Example 17, TABLE-US-00036 in text.md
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
| 1 | 14.7572 | 1.3018 | 1.85478 / 24.8 | element 1 |
| 2 | 6.1786 | 1.4509 | air |  |
| 3 | 26.9372 | 0.9998 | 1.7995 / 42.32 | element 2 |
| 4 | 8.593 | 1.2699 | air |  |
| 5 | 42.0601 | 1.0098 | 1.651 / 56.24 | element 3 |
| 6 | 6.4719 | 3.6282 | 1.834 / 37.17 | element 4 |
| 7 | -13.6604 | 0.1002 | air |  |
| 8 | 7.0008 | 0.9999 | 1.52841 / 76.45 | element 5 |
| 9 | 3.1793 | 1.0544 | air |  |
| 10 | 5.8076 | 1.8628 | 1.834 / 37.16 | element 6 |
| 11 | 7.6254 | 1.0455 | air |  |
| 12 | infinity | 0.5002 | air | stop |
| 13 | -18.6385 | 2.5097 | 1.69931 / 51.12 | element 7 |
| 14 | -5.1996 | 0.0998 | air |  |
| 15 | 23.3879 | 0.9998 | 1.89286 / 20.36 | element 8 |
| 16 | 8.367 | 0.4998 | air |  |
| 17 | 15.1456 | 4.3112 | 1.497 / 81.54 | element 9 |
| 18 | -6.6856 | 0.7498 | 1.7995 / 42.32 | element 10 |
| 19 | -13.0377 | 3.7616 | air |  |
| 20 | 86.5578 | 2.9311 | 1.497 / 81.54 | element 11 |
| 21 | -15.9019 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3512 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00036 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.34 | mm | 0.0294 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
