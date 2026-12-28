# Camera lens, 23 elements, 51.515 mm, f/2.88

- lens: US9389400B2/example-6
- source: US9389400B2
- example: Example 6, TABLE-US-00016 in text.md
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
| 1 | 379.59503 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 87.06343 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -423.40525 | 0.2 | air |  |
| 4 | 77.08956 | 6.6 | 1.43875 / 94.94 | element 3 |
| 5 | 505.15031 | 0.2 | air |  |
| 6 | 74.14509 | 4.95 | 1.497 / 81.54 | element 4 |
| 7 | 428.65265 | 1.199 | air |  |
| 8 | 95.00168 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -42.18184 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 25.82252 | 4.852 | air |  |
| 11 | -127.50772 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 27.56506 | 4 | 1.84661 / 23.88 | element 8 |
| 13 | 102.1249 | 3.395 | air |  |
| 14 | -31.04306 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 593.08219 | 13.697 | air |  |
| 16 | -587.37289 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -43.88242 | 0.1 | air |  |
| 18 | 78.12881 | 4.31 | 1.618 / 63.33 | element 11 |
| 19 | -42.34007 | 1.15 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 32.001 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 27.72433 | 6.373 | 1.497 / 81.54 | element 13 |
| 23 | -59.65321 | 0.15 | air |  |
| 24 | 34.01198 | 2.55 | 1.65412 / 39.68 | element 14 |
| 25 | 93.88248 | 1.61 | air |  |
| 26 | -54.4121 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 23.35543 | 5.569 | 1.497 / 81.54 | element 16 |
| 28 | -77.98799 | 2.5 | air |  |
| 29 | 394.61491 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -24.49939 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 37.65964 | 2.511 | air |  |
| 32 | -48.39346 | 1.05 | 1.801 / 34.97 | element 19 |
| 33 | 60.29812 | 4.948 | air |  |
| 34 | 52.39389 | 5.299 | 1.8 / 29.84 | element 20 |
| 35 | -39.28541 | 3.134 | air |  |
| 36 | 53.7555 | 7.501 | 1.48749 / 70.24 | element 21 |
| 37 | -26.62926 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -98.73317 | 6.921 | air |  |
| 39 | -26.89205 | 1.31 | 1.91082 / 35.25 | element 23 |
| 40 | -46.99846 | 18.856 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.001353 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.515 | mm | 0.206 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
