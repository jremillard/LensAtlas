# Camera lens, 23 elements, 51.517 mm, f/2.88

- lens: US9389400B2/example-1
- source: US9389400B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.517
- f_number: 2.88
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.517 mm at f/2.88, with a half field of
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
| 1 | 274.96102 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 77.90148 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -1203.4729 | 0.2 | air |  |
| 4 | 97.12166 | 5 | 1.43875 / 94.94 | element 3 |
| 5 | 3892.40898 | 0.2 | air |  |
| 6 | 62.76476 | 6 | 1.497 / 81.54 | element 4 |
| 7 | 583.05158 | 1.647 | air |  |
| 8 | 110.71627 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -42.66766 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 24.37958 | 4.958 | air |  |
| 11 | -78.43069 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 25.54612 | 5.501 | 1.84661 / 23.88 | element 8 |
| 13 | 105.31259 | 4.001 | air |  |
| 14 | -28.87373 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 391.32559 | 11.849 | air |  |
| 16 | -349.16836 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -38.22034 | 0.1 | air |  |
| 18 | 63.65733 | 4.31 | 1.618 / 63.33 | element 11 |
| 19 | -39.25049 | 1.15 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 32.001 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 27.59915 | 6.985 | 1.497 / 81.54 | element 13 |
| 23 | -58.46986 | 0.15 | air |  |
| 24 | 34.60348 | 2.55 | 1.65412 / 39.68 | element 14 |
| 25 | 95.9699 | 1.61 | air |  |
| 26 | -53.62431 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 22.84961 | 6.512 | 1.497 / 81.54 | element 16 |
| 28 | -84.57206 | 2.5 | air |  |
| 29 | 293.69564 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -23.04083 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 33.63593 | 2.693 | air |  |
| 32 | -43.53615 | 1.05 | 1.801 / 34.97 | element 19 |
| 33 | 62.25169 | 3.752 | air |  |
| 34 | 51.53927 | 6.921 | 1.8 / 29.84 | element 20 |
| 35 | -39.86271 | 3.848 | air |  |
| 36 | 50.27571 | 7.368 | 1.48749 / 70.24 | element 21 |
| 37 | -26.02866 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -69.728 | 3.069 | air |  |
| 39 | -30.18711 | 1.31 | 1.91082 / 35.25 | element 23 |
| 40 | -51.30966 | 26.063 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 1.997477 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.517 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
