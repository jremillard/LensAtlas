# Zoom lens, 17 elements, 72.087 to 291.231 mm, f/4.12 to 5.77

- lens: US12055699B2/example-4
- source: US12055699B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.087 to 291.231
- f_number: 4.12 to 5.77
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.087 to 291.231 mm at f/4.12 to 5.77, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.087 | 4.12 | 10.8 | 1.018 | 18.532 | 7.648 | 12.847 | 3.361 |
| 2 | 144.174 | 4.65 | 5.5 | 41.596 | 9.309 | 10.071 | 11.439 | 11.545 |
| 3 | 291.231 | 5.77 | 2.8 | 72.481 | 1.726 | 18.476 | 2.292 | 19.862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 254.07527 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 100.16956 | 6.274 | 1.48749 / 70.42 | element 2 |
| 3 | -270.04988 | 0.1 | air |  |
| 4 | 83.92452 | 4.568 | 1.497 / 81.59 | element 3 |
| 5 | 394.41685 | d5 | air |  |
| 6 | 183.49891 | 2.446 | 1.48749 / 70.42 | element 4 |
| 7 | -183.53469 | 13.227 | air |  |
| 8 | infinity | 1.011 | 1.83481 / 42.74 | element 5 |
| 9 | 17.99368 | 3.25 | 1.89286 / 20.36 | element 6 |
| 10 | 37.83196 | 2.965 | air |  |
| 11 | -31.07695 | 1 | 1.95375 / 32.32 | element 7 |
| 12 | -72.72799 | d12 | air |  |
| 13 | infinity | 0.75 | air | stop |
| 14 | 20.19515 | 3.89 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 80.22129 | 7.855 | air | asphere |
| 16 | 36.93867 | 1 | 1.883 / 39.22 | element 9 |
| 17 | 14.36717 | 5.074 | 1.497 / 81.59 | element 10 |
| 18 | -250.6947 | d18 | air |  |
| 19 | 134.07652 | 2.386 | 1.788 / 47.37 | element 11 |
| 20 | -49.43463 | 0.857 | air |  |
| 21 | -23.56084 | 1.135 | 1.6398 / 34.47 | element 12 |
| 22 | 23.56084 | 3.75 | 1.8707 / 40.73 | element 13 |
| 23 | -45.52795 | d23 | air |  |
| 24 | 58.98198 | 1 | 1.741 / 52.64 | element 14 |
| 25 | 18.33857 | 1.453 | air |  |
| 26 | 144.88405 | 3.857 | 1.64769 / 33.79 | element 15 |
| 27 | -14.74163 | 1 | 1.788 / 47.37 | element 16 |
| 28 | 175.58333 | d28 | air |  |
| 29 | -33.66681 | 2.601 | 1.8061 / 33.27 | element 17 |
| 30 | -24.66375 | 26.221 | air |  |
| 31 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 32 | infinity | 1.127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.669388E-06 | -8.3412472E-07 | 2.1943876E-07 | -3.389993E-08 | 2.4176128E-09 | -2.4787767E-11 | -5.2428815E-12 |
| 15 | 0 | 7.7614047E-06 | -9.5064558E-07 | 2.4003477E-07 | -3.7251968E-08 | 3.2647523E-09 | -1.2773873E-10 | -1.3309567E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.087 | mm | 0.288 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 144.174 | mm | 0.577 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 291.231 | mm | 1.16 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
