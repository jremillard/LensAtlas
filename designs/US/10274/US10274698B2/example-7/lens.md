# Camera lens, 21 elements, 51.843 mm, f/2.75

- lens: US10274698B2/example-7
- source: US10274698B2
- example: Example 7, TABLE-US-00019 in text.md
- type: camera lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.843
- f_number: 2.75
- half_field_deg: 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 21
elements with spherical surfaces only. The focal length is 51.843 mm at f/2.75, with a half field of
15.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -437.49696 | 2.2 | 1.48749 / 70.24 | element 1 |
| 2 | 53.00212 | 2.314 | air |  |
| 3 | 56.12068 | 4.498 | 1.80518 / 25.42 | element 2 |
| 4 | 101.4395 | 5.525 | air |  |
| 5 | -251.79787 | 2.2 | 1.91082 / 35.25 | element 3 |
| 6 | 293.38827 | 0.854 | air |  |
| 7 | 194.0446 | 7.723 | 1.497 / 81.54 | element 4 |
| 8 | -94.83711 | 9.271 | air |  |
| 9 | 89.44581 | 2.3 | 1.78529 / 25.74 | element 5 |
| 10 | 47.99611 | 9.861 | 1.497 / 81.54 | element 6 |
| 11 | 20662.40443 | 0.12 | air |  |
| 12 | 66.14819 | 5.346 | 1.66042 / 58.48 | element 7 |
| 13 | 203.30357 | 1.365 | air |  |
| 14 | 42.99352 | 6.864 | 1.48749 / 70.24 | element 8 |
| 15 | -615.74631 | 0.999 | air |  |
| 16 | 137.57499 | 2.093 | 1.72916 / 54.68 | element 9 |
| 17 | 29.74855 | 6.239 | air |  |
| 18 | -66.24496 | 1.001 | 1.62617 / 60.57 | element 10 |
| 19 | 35.11754 | 0.941 | air |  |
| 20 | 37.88097 | 5.017 | 1.81932 / 24.93 | element 11 |
| 21 | -213.41456 | 3.333 | air |  |
| 22 | -52.51048 | 0.999 | 1.89254 / 38.75 | element 12 |
| 23 | 590.54449 | 40.54 | air |  |
| 24 | infinity | 1.549 | air | stop |
| 25 | 125.92581 | 2.702 | 1.84667 / 23.83 | element 13 |
| 26 | -172.92957 | 0.199 | air |  |
| 27 | 31.11702 | 9.25 | 1.53775 / 74.7 | element 14 |
| 28 | -30.34845 | 1.099 | 1.91125 / 28.68 | element 15 |
| 29 | 156.0421 | 6.793 | air |  |
| 30 | 1708.93466 | 3.981 | 1.84667 / 23.79 | element 16 |
| 31 | -41.03903 | 1.002 | air |  |
| 32 | 34.02331 | 4.868 | 1.99905 / 19.61 | element 17 |
| 33 | 16.83638 | 4.846 | 1.78952 / 42.52 | element 18 |
| 34 | 74.60924 | 1.715 | air |  |
| 35 | -400.167 | 4.67 | 1.43875 / 94.66 | element 19 |
| 36 | -25.45485 | 1 | 1.95375 / 32.32 | element 20 |
| 37 | 28.35071 | 12.799 | air |  |
| 38 | 45.11234 | 3.987 | 1.8765 / 21.26 | element 21 |
| 39 | -750.24384 | 0 | air |  |
| 40 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 41 | infinity | 26.174 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.843 | mm | 0.207 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
