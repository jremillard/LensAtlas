# Zoom lens, 22 elements, 71.4 to 196 mm, f/2.87 to 2.86

- lens: US12222478B2/example-5
- source: US12222478B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.87 to 2.86
- half_field_deg: 16.83 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 22 elements with spherical surfaces only. The focal length
is 71.4 to 196 mm at f/2.87 to 2.86, with a half field of 16.83 to 6.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d30 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.865 | 16.833 | 2.882 | 50.3 | 17.27 | 2 | 53.81859 |
| 2 | 140 | 2.937 | 8.547 | 35.671 | 17.511 | 14.466 | 4.804 | 53.818729 |
| 3 | 196 | 2.862 | 6.099 | 50.879 | 2.303 | 17.27 | 2 | 53.82005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.9968 | 2.8 | 1.95 / 29.37 | element 1 |
| 2 | 87.1284 | 9.9 | 1.49782 / 82.57 | element 2 |
| 3 | -1437.7034 | 0.1 | air |  |
| 4 | 97.3639 | 7.7 | 1.456 / 91.37 | element 3 |
| 5 | 657.2584 | d5 | air |  |
| 6 | 73.3211 | 2.4 | 1.68348 / 54.8 | element 4 |
| 7 | 33.4326 | 10.25 | air |  |
| 8 | -134.276 | 2 | 1.62731 / 59.3 | element 5 |
| 9 | 104.3177 | 2 | air |  |
| 10 | 55.9364 | 4.4 | 1.84666 / 23.78 | element 6 |
| 11 | 193.3567 | 3.55 | air |  |
| 12 | -72.8793 | 2.2 | 1.62731 / 59.3 | element 7 |
| 13 | 610.0253 | d13 | air |  |
| 14 | infinity | 2.5 | air | stop |
| 15 | 667.5061 | 3.7 | 1.83481 / 42.73 | element 8 |
| 16 | -127.3487 | 0.2 | air |  |
| 17 | 91.7403 | 3.85 | 1.59319 / 67.9 | element 9 |
| 18 | infinity | 0.2 | air |  |
| 19 | 52.702 | 4.9 | 1.49782 / 82.57 | element 10 |
| 20 | 340.983 | 2.12 | air |  |
| 21 | -123.5481 | 2.2 | 2.001 / 29.13 | element 11 |
| 22 | 172.9724 | 4.55 | air |  |
| 23 | 104.9767 | 5.75 | 1.90265 / 35.72 | element 12 |
| 24 | -70.9523 | 2.2 | 1.58144 / 40.98 | element 13 |
| 25 | 42.9618 | d25 | air |  |
| 26 | 69.6971 | 4.8 | 1.49782 / 82.57 | element 14 |
| 27 | -171.2975 | 0.1 | air |  |
| 28 | 43.3301 | 2 | 1.95 / 29.37 | element 15 |
| 29 | 28.6216 | 5.55 | 1.59319 / 67.9 | element 16 |
| 30 | 175.1153 | d30 | air |  |
| 31 | 59.1962 | 1.8 | 1.804 / 46.6 | element 17 |
| 32 | 33.4254 | 5.15 | air |  |
| 33 | 127.3817 | 3.35 | 1.84666 / 23.78 | element 18 |
| 34 | -127.3822 | 1.6 | 1.68348 / 54.8 | element 19 |
| 35 | 43.0982 | 2.539 | air |  |
| 36 | infinity | 1.6 | 1.95375 / 32.32 | element 20 |
| 37 | 71.1938 | 3.75 | air |  |
| 38 | 107.032 | 3.85 | 1.59319 / 67.9 | element 21 |
| 39 | -166.0515 | 0.15 | air |  |
| 40 | 49.837 | 3.9 | 1.71999 / 50.27 | element 22 |
| 41 | 161.1123 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.818 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.833 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.818 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.547 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.818 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.099 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
