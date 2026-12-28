# Camera lens, 12 elements, 8.22 mm, f/5.6

- lens: US12791833B2/example-9
- source: US12791833B2
- example: Example 9, TABLE-US-00020 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.22
- f_number: 5.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 8.22 mm at f/5.6, with a half field of
35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0998 | 0.9999 | 1.85478 / 24.8 | element 1 |
| 2 | 5.1326 | 1.1394 | air |  |
| 3 | 14.3241 | 1.0002 | 1.8515 / 40.78 | element 2 |
| 4 | 5.1176 | 1.3922 | air |  |
| 5 | -27.8278 | 1.0101 | 1.53172 / 48.84 | element 3 |
| 6 | 5.6606 | 3.4601 | 1.8919 / 37.13 | element 4 |
| 7 | -12.3368 | 0.0998 | air |  |
| 8 | 14.8803 | 0.9998 | 1.56732 / 42.82 | element 5 |
| 9 | 4.0891 | 0.2963 | air |  |
| 10 | 5.5237 | 1.9495 | 1.95375 / 32.32 | element 6 |
| 11 | 12.167 | 1.0264 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | 28.7989 | 2.2417 | 1.755 / 52.32 | element 7 |
| 14 | -7.8263 | 0.1001 | air |  |
| 15 | -59.0524 | 1.0001 | 1.80518 / 25.42 | element 8 |
| 16 | 7.0041 | 1.5402 | air |  |
| 17 | 9.2035 | 7.1204 | 1.43875 / 94.66 | element 9 |
| 18 | -5.0594 | 0.7502 | 1.94595 / 17.98 | element 10 |
| 19 | -8.7848 | 0.1001 | air |  |
| 20 | -23.3588 | 0.7498 | 1.497 / 81.54 | element 11 |
| 21 | -34.3122 | 0.6462 | air |  |
| 22 | 32.3761 | 2.7987 | 1.94595 / 17.98 | element 12 |
| 23 | -28.8505 | 0 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.14 |  |
| 25 | infinity | 3.8354 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.22 | mm | 0.0329 | printed | TABLE-US-00020 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.15 | mm | 0.0206 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
