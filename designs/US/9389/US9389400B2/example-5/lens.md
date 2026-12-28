# Camera lens, 23 elements, 51.515 mm, f/2.88

- lens: US9389400B2/example-5
- source: US9389400B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.515
- f_number: 2.88
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.515 mm at f/2.88, with a half field of
15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.24145 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 78.18266 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -340.82791 | 0.2 | air |  |
| 4 | 66.71039 | 6.6 | 1.43875 / 94.94 | element 3 |
| 5 | 720.82813 | 0.2 | air |  |
| 6 | 71.57189 | 4.95 | 1.497 / 81.54 | element 4 |
| 7 | 271.9872 | 1.199 | air |  |
| 8 | 100.51474 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -47.31525 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 25.05895 | 5.799 | air |  |
| 11 | -81.14905 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 26.42066 | 5.385 | 1.84661 / 23.88 | element 8 |
| 13 | 110.30764 | 3.945 | air |  |
| 14 | -30.83422 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 339.66055 | 14.144 | air |  |
| 16 | -578.30556 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -44.53935 | 0.1 | air |  |
| 18 | 76.28815 | 4.31 | 1.618 / 63.33 | element 11 |
| 19 | -43.38154 | 1.15 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 27.855 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 27.81766 | 6.849 | 1.497 / 81.54 | element 13 |
| 23 | -58.16078 | 0.15 | air |  |
| 24 | 34.51417 | 2.55 | 1.65412 / 39.68 | element 14 |
| 25 | 107.98255 | 1.61 | air |  |
| 26 | -54.74993 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 23.44507 | 5.499 | 1.497 / 81.54 | element 16 |
| 28 | -83.55949 | 2.5 | air |  |
| 29 | 343.99918 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -24.56535 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 39.79185 | 2.559 | air |  |
| 32 | -45.16452 | 1.05 | 1.801 / 34.97 | element 19 |
| 33 | 60.11939 | 4.533 | air |  |
| 34 | 51.91667 | 6.541 | 1.8 / 29.84 | element 20 |
| 35 | -39.70261 | 4 | air |  |
| 36 | 54.95096 | 6.95 | 1.48749 / 70.24 | element 21 |
| 37 | -27.73386 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -89.67633 | 3.413 | air |  |
| 39 | -27.1578 | 1.31 | 1.91082 / 35.25 | element 23 |
| 40 | -45.53256 | 24.577 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 1.998324 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.515 | mm | 0.206 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
