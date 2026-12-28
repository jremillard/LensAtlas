# Zoom lens, 10 elements, 5.275 to 12.378 mm, f/2.08 to 2.81

- lens: US8446520B2/embodiment-14
- source: US8446520B2
- example: Embodiment 14, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.275 to 12.378
- f_number: 2.08 to 2.81
- half_field_deg: 45.16 to 20.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.275 to 12.378 mm at f/2.08 to
2.81, with a half field of 45.16 to 20.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.275 | 2.07998 | 45.16 | 20.5042 | 7.0596 | 4.3377 | 4.7142 | 0.891824 |
| 2 | 8.0447 | 2.40399 | 31.3231 | 8.5076 | 5.9981 | 6.123 | 6.0515 | 0.878038 |
| 3 | 12.378 | 2.80753 | 20.9681 | 1.5 | 3 | 7.5808 | 8.9806 | 0.89669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.24 | 1.7 | 1.8047 / 41 | element 1 |
| 2 | 7.76 | 4.309 | air | asphere |
| 3 | 14.859 | 1.8 | 1.94595 / 18 | element 2 |
| 4 | 23.494 | d4 | air |  |
| 5 | 11.627 | 1.52 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 142.857 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | 142.857 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 13.323 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 12.801 | 3 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -36.794 | 1.569 | air |  |
| 12 | 10.372 | 1.768 | 1.83481 / 42.7 | element 7 |
| 13 | -13.185 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -13.185 | 0.4 | 1.7552 / 27.5 | element 9 |
| 15 | 6.104 | d15 | air |  |
| 16 | 18.919 | 1.458 | 1.60602 / 57.4 | element 10 |
| 17 | -49.239 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.28649 | 4.25785E-04 | -2.79189E-06 | 2.37543E-08 | -9.54904E-11 | -1.07445E-15 |
| 5 | 3.61159 | -3.16565E-04 | -9.25957E-06 | 1.86987E-07 | -1.6232E-08 | -4.8045E-19 |
| 10 | 0.0770809 | -1.57049E-04 | 3.10975E-06 | -3.50418E-07 | 1.0786E-08 | 0 |
| 17 | 0 | 8.39459E-06 | 8.89406E-06 | -1.1845E-06 | 6.69475E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.275 | mm | 0.0211 | printed | TABLE-US-00039 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89182 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.16 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 8.0447 | mm | 0.0322 | printed | TABLE-US-00039 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87805 | mm | 0.006 | printed | TABLE-US-00039 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.3231 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 12.378 | mm | 0.0495 | printed | TABLE-US-00039 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89672 | mm | 0.00619 | printed | TABLE-US-00039 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.9681 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
