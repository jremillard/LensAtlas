# Camera lens, 10 elements, 62.41 mm, f/2.89

- lens: US9952405B2/example-6
- source: US9952405B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 62.41
- f_number: 2.89
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 62.41 mm at f/2.89, with a half field
of 25.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.0807 | 4.16 | 1.95375 / 32.32 | element 1 |
| 2 | 64.9141 | 0.13 | air |  |
| 3 | 20.9422 | 5.21 | 1.48749 / 70.24 | element 2 |
| 4 | 109.2184 | 0.05 | air |  |
| 5 | 91.5454 | 1.59 | 1.69895 / 30.13 | element 3 |
| 6 | 15.4158 | 7.378 | air |  |
| 7 | infinity | 11.7 | air | stop |
| 8 | -18.8939 | 2.39 | 1.59282 / 68.62 | element 4 |
| 9 | -15.9781 | 1.05 | 1.5927 / 35.31 | element 5 |
| 10 | -37.0896 | 0.68 | air |  |
| 11 | -58.4714 | 4.13 | 1.788 / 47.37 | element 6 |
| 12 | -32.2205 | 0.09 | air |  |
| 13 | -152.8444 | 4.2 | 1.816 / 46.62 | element 7 |
| 14 | -38.271 | 1.29 | air |  |
| 15 | 97.9518 | 6.94 | 1.6968 / 55.53 | element 8 |
| 16 | -52.325 | 1.49 | 1.60342 / 38.03 | element 9 |
| 17 | 133.4858 | 4.87 | air |  |
| 18 | -120.0034 | 1.48 | 1.755 / 52.32 | element 10 |
| 19 | 3200.1859 | 27.7298 | air |  |
| 20 | infinity | 3 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.5692 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62.41 | mm | 0.25 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 30.28 | mm | 0.121 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
