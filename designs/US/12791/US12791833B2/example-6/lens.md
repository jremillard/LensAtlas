# Camera lens, 11 elements, 6.26 mm, f/5.6

- lens: US12791833B2/example-6
- source: US12791833B2
- example: Example 6, TABLE-US-00014 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 5.6
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 6.26 mm at f/5.6, with a half field of
36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.8573 | 0.9998 | 1.84666 / 23.78 | element 1 |
| 2 | 5.1869 | 0.8581 | air |  |
| 3 | 10.1943 | 0.9998 | 1.83481 / 42.74 | element 2 |
| 4 | 5.0234 | 1.179 | air |  |
| 5 | -40.633 | 1.0102 | 1.497 / 81.54 | element 3 |
| 6 | 5.3251 | 3.3578 | 1.8919 / 37.13 | element 4 |
| 7 | -14.6356 | 0.0998 | air |  |
| 8 | 20.0768 | 0.9999 | 1.69895 / 30.13 | element 5 |
| 9 | 3.6793 | 0.3038 | air |  |
| 10 | 8.2921 | 1.9191 | 1.89286 / 20.36 | element 6 |
| 11 | 29.9238 | 1.0869 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | 20.5518 | 2.8535 | 1.804 / 46.53 | element 7 |
| 14 | -6.1019 | 1.4645 | air |  |
| 15 | -38.2796 | 0.9998 | 1.85896 / 22.73 | element 8 |
| 16 | 7.4766 | 0.7632 | air |  |
| 17 | 11.067 | 5.4626 | 1.497 / 81.54 | element 9 |
| 18 | -4.375 | 0.7501 | 1.89286 / 20.36 | element 10 |
| 19 | -7.8773 | 0.4586 | air |  |
| 20 | 23.6538 | 2.4553 | 1.95906 / 17.47 | element 11 |
| 21 | -47.7742 | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 3.8711 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
