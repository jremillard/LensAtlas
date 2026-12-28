# Camera lens, 23 elements, 51.526 mm, f/2.88

- lens: US9389400B2/example-9
- source: US9389400B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.526
- f_number: 2.88
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.526 mm at f/2.88, with a half field of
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
| 1 | 257.91881 | 2.39 | 1.834 / 37.16 | element 1 |
| 2 | 73.18612 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -329.42308 | 0.2 | air |  |
| 4 | 62.30117 | 6.6 | 1.437 / 95.1 | element 3 |
| 5 | 849.43043 | 0.2 | air |  |
| 6 | 72.8723 | 4.95 | 1.497 / 81.54 | element 4 |
| 7 | 263.7854 | 1.199 | air |  |
| 8 | 107.78333 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -47.76821 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 25.18309 | 5.631 | air |  |
| 11 | -93.23488 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 26.34063 | 3.999 | 1.84661 / 23.88 | element 8 |
| 13 | 99.67576 | 4 | air |  |
| 14 | -31.0964 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 318.83279 | 14.542 | air |  |
| 16 | -974.57258 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -43.76266 | 0.1 | air |  |
| 18 | 65.14269 | 4.31 | 1.53775 / 74.7 | element 11 |
| 19 | -49.97731 | 1.15 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 26.846 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 28.69392 | 7.001 | 1.497 / 81.54 | element 13 |
| 23 | -59.87797 | 0.15 | air |  |
| 24 | 34.0959 | 2.55 | 1.65412 / 39.68 | element 14 |
| 25 | 85.63948 | 1.61 | air |  |
| 26 | -54.93056 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 24.95033 | 6.359 | 1.497 / 81.54 | element 16 |
| 28 | -76.31225 | 2.5 | air |  |
| 29 | 141.63653 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -23.83965 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 30.73799 | 2.499 | air |  |
| 32 | -37.50492 | 1.05 | 1.801 / 34.97 | element 19 |
| 33 | 53.05759 | 2.617 | air |  |
| 34 | 55.65453 | 6.802 | 1.834 / 37.16 | element 20 |
| 35 | -41.09507 | 4.001 | air |  |
| 36 | 52.54294 | 6.611 | 1.48749 / 70.24 | element 21 |
| 37 | -38.16059 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -57.00236 | 3.27 | air |  |
| 39 | -28.1903 | 1.31 | 1.91082 / 35.25 | element 23 |
| 40 | -47.93144 | 28.451 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.004152 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.526 | mm | 0.206 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
