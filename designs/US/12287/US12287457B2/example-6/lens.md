# Camera lens, 19 elements, 32.018 mm, f/1.03

- lens: US12287457B2/example-6
- source: US12287457B2
- example: Example 6, TABLE-US-00020 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.018
- f_number: 1.03
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
19 elements with spherical surfaces only. The focal length is 32.018 mm at f/1.03, with a half field
of 25.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.18024 | 2 | 1.49479 / 65.2 | element 1 |
| 2 | 29.47046 | 18.106 | air |  |
| 3 | -36.84151 | 1.86 | 1.67719 / 31.63 | element 2 |
| 4 | -1489.58852 | 5.376 | 1.94487 / 17.76 | element 3 |
| 5 | -112.5959 | 0.543 | air |  |
| 6 | 14168.97705 | 3.976 | 1.92303 / 18.85 | element 4 |
| 7 | -143.82995 | 1.61 | 1.62034 / 35.97 | element 5 |
| 8 | 119.16826 | 0.334 | air |  |
| 9 | 90.16679 | 17.02 | 1.59334 / 61.41 | element 6 |
| 10 | -35.19591 | 2 | 1.95777 / 19.6 | element 7 |
| 11 | -55.64928 | 0.1 | air |  |
| 12 | 442.67467 | 4 | 2 / 15 | element 8 |
| 13 | -281.775 | 2.067 | air |  |
| 14 | 107.5344 | 9.938 | 1.58991 / 61.54 | element 9 |
| 15 | -130.88888 | 0.1 | air |  |
| 16 | 54.47414 | 3.454 | 1.61128 / 60.72 | element 10 |
| 17 | 84.19147 | 1.14 | air |  |
| 18 | 32.10976 | 9.257 | 1.92245 / 35.76 | element 11 |
| 19 | 117.96927 | 1 | 1.99193 / 22.8 | element 12 |
| 20 | 30.99102 | 3.205 | air |  |
| 21 | 70.43978 | 1.3 | 1.80198 / 24.9 | element 13 |
| 22 | 23.0145 | 7 | air |  |
| 23 | infinity | 7 | air | stop |
| 24 | 81.6695 | 2.5 | 1.95028 / 32.97 | element 14 |
| 25 | -319.96827 | 2.713 | air |  |
| 26 | -25.82889 | 1.2 | 1.97068 / 16.51 | element 15 |
| 27 | -90.31078 | 5.672 | 1.618 / 63.33 | element 16 |
| 28 | -28.34558 | 0.1 | air |  |
| 29 | 48.38611 | 5 | 1.9611 / 31.89 | element 17 |
| 30 | -74.68695 | 1.21 | 1.52755 / 49.83 | element 18 |
| 31 | 25.37518 | 3 | air |  |
| 32 | 59.81778 | 4.066 | 1.93892 / 29.21 | element 19 |
| 33 | -169.40853 | 11.01 | air |  |
| 34 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 35 | infinity | 1.31 | air |  |
| 36 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 37 | infinity | 1.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.018 | mm | 0.128 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
