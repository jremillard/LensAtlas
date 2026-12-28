# Zoom lens, 14 elements, 12.74 to 734.488 mm, f/3.9 to 7.5

- lens: US10295807B2/example-7
- source: US10295807B2
- example: Example 7, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.74 to 734.488
- f_number: 3.9 to 7.5
- half_field_deg: 20.2 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 12.74 to 734.488 mm at f/3.9 to 7.5, with
a half field of 20.2 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 12.74 | 3.9 | 20.2 | 2.871 | 194.778 | 4.183 |
| 2 | 80.456 | 4.71 | 3.3 | 94.551 | 86.151 | 21.13 |
| 3 | 734.488 | 7.5 | 0.4 | 130.752 | 3.335 | 67.746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.41564 | 2.52 | 1.48749 / 70.24 | element 1 |
| 2 | 125.68133 | 15.158 | 1.43875 / 94.94 | element 2 |
| 3 | -319.57785 | 9.708 | air |  |
| 4 | 133.17648 | 14.534 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 2.064 | air |  |
| 6 | -580.86386 | 4 | 1.801 / 34.97 | element 4 |
| 7 | 426.05938 | d7 | air |  |
| 8 | 97.93224 | 2.41 | 2.00069 / 25.46 | element 5 |
| 9 | 23.45298 | 3.298 | 1.94595 / 17.98 | element 6 |
| 10 | 33.79631 | 5.553 | air |  |
| 11 | -36.9332 | 7 | 1.95906 / 17.47 | element 7 |
| 12 | -20.44514 | 1.02 | 1.91082 / 35.25 | element 8 |
| 13 | -236.55113 | d13 | air |  |
| 14 | 79.29405 | 2.745 | 1.618 / 63.33 | element 9 |
| 15 | -109.22288 | 0.1 | air |  |
| 16 | 50.98889 | 1 | 1.90366 / 31.31 | element 10 |
| 17 | 26.1184 | 3.565 | 1.618 / 63.33 | element 11 |
| 18 | 1936.71499 | d18 | air |  |
| 19 | infinity | 5.386 | air | stop |
| 20 | -43.27393 | 1 | 1.5168 / 64.2 | element 12 |
| 21 | -355.60325 | 22.85 | air |  |
| 22 | 578.08958 | 2.074 | 1.5168 / 64.2 | element 13 |
| 23 | -37.48658 | 6.336 | air |  |
| 24 | 14.93558 | 2.128 | 1.83481 / 42.72 | element 14 |
| 25 | 11.9352 | 20 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 14.505 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.74 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 80.456 | mm | 0.322 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 734.488 | mm | 2.94 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
