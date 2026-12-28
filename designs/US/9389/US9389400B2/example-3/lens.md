# Camera lens, 23 elements, 50.359 mm, f/2.89

- lens: US9389400B2/example-3
- source: US9389400B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.359
- f_number: 2.89
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 50.359 mm at f/2.89, with a half field of
15.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 263.09263 | 2.312 | 1.881 / 40.14 | element 1 |
| 2 | 65.86876 | 7.199 | 1.497 / 81.54 | element 2 |
| 3 | -571.641 | 0.262 | air |  |
| 4 | 65.97392 | 6.2 | 1.45562 / 91.31 | element 3 |
| 5 | 1175.27258 | 0.209 | air |  |
| 6 | 81.36467 | 5.5 | 1.53775 / 74.7 | element 4 |
| 7 | 614.16494 | 1.199 | air |  |
| 8 | 120.18724 | 5.912 | 1.72047 / 34.71 | element 5 |
| 9 | -42.77946 | 1.2 | 1.6223 / 53.17 | element 6 |
| 10 | 26.3017 | 5.468 | air |  |
| 11 | -3031.67199 | 1.009 | 1.43875 / 94.94 | element 7 |
| 12 | 24.69032 | 4.403 | 1.84661 / 23.88 | element 8 |
| 13 | 52.10852 | 4.001 | air |  |
| 14 | -29.01944 | 0.999 | 1.883 / 40.76 | element 9 |
| 15 | 677.75184 | 16.502 | air |  |
| 16 | -624.58221 | 3.099 | 1.91082 / 35.25 | element 10 |
| 17 | -48.99609 | 0.1 | air |  |
| 18 | 84.61141 | 4.859 | 1.62041 / 60.29 | element 11 |
| 19 | -45.52887 | 1.1 | 1.84666 / 23.78 | element 12 |
| 20 | -11814.82817 | 32.001 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 28.94841 | 7.001 | 1.497 / 81.54 | element 13 |
| 23 | -70.94964 | 2.298 | air |  |
| 24 | 35.48837 | 2.499 | 1.65412 / 39.68 | element 14 |
| 25 | 125.19811 | 1.799 | air |  |
| 26 | -55.44889 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 24.47948 | 7.501 | 1.497 / 81.54 | element 16 |
| 28 | -71.45146 | 2.001 | air |  |
| 29 | 93.11345 | 4.16 | 1.80518 / 25.42 | element 17 |
| 30 | -26.87211 | 0.849 | 1.58313 / 59.37 | element 18 |
| 31 | 26.83474 | 3.501 | air |  |
| 32 | -31.98401 | 0.901 | 1.801 / 34.97 | element 19 |
| 33 | 64.79704 | 2.718 | air |  |
| 34 | 52.3416 | 5.499 | 1.8 / 29.84 | element 20 |
| 35 | -36.46191 | 4.001 | air |  |
| 36 | 56.45949 | 7.31 | 1.48749 / 70.24 | element 21 |
| 37 | -23.44294 | 1.199 | 1.80518 / 25.42 | element 22 |
| 38 | -60.82914 | 2.999 | air |  |
| 39 | -26.37941 | 1.199 | 1.91082 / 35.25 | element 23 |
| 40 | -35.96318 | 22.238 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.00719 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.359 | mm | 0.201 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
