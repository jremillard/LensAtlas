# Zoom lens, 17 elements, 81.5 to 392 mm, f/4.7 to 5.8

- lens: US8339712B2/example-4
- source: US8339712B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.5 to 392
- f_number: 4.7 to 5.8
- half_field_deg: 15.05 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus with the same, and method for manufacturing variable magnification optical system". It has
17 elements with spherical surfaces only. The focal length is 81.5 to 392 mm at f/4.7 to 5.8, with a
half field of 15.05 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.5 | 4.7 | 15.05 | 1 | 65.91 | 7.37 | 38.09 | 26.83 | 54.991804 |
| 2 | 200 | 5.6 | 6.1 | 32.52 | 26.19 | 15.57 | 29.93 | 25.29 | 64.704785 |
| 3 | 392 | 5.8 | 3.05 | 51.64 | 1.03 | 21.61 | 44.81 | 1.61 | 73.542737 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.7243 | 2.5 | 1.79504 | element 1 |
| 2 | 87.6167 | 10 | 1.49782 | element 2 |
| 3 | -766.3399 | 0.2 | air |  |
| 4 | 80.4609 | 9 | 1.49782 | element 3 |
| 5 | 1010.7373 | d5 | air |  |
| 6 | 171.2447 | 2.8 | 1.79952 | element 4 |
| 7 | 39.8614 | 3.8 | air |  |
| 8 | 51.817 | 1.6 | 1.6779 | element 5 |
| 9 | 39.465 | 3.7 | 1.79504 | element 6 |
| 10 | 67.3033 | 4.7 | air |  |
| 11 | -69.4371 | 1.9 | 1.6968 | element 7 |
| 12 | 44.2653 | 3.6 | 1.7847 | element 8 |
| 13 | 222.7146 | d13 | air |  |
| 14 | 119.968 | 3.1 | 1.7725 | element 9 |
| 15 | 639.3796 | 0.2 | air |  |
| 16 | 58.2905 | 5.6 | 1.49782 | element 10 |
| 17 | -128.545 | 2.2 | 1.80809 | element 11 |
| 18 | -422.5145 | d18 | air |  |
| 19 | -103.3774 | 2 | 1.48749 | element 12 |
| 20 | 2465.6583 | 3 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 209.8911 | 4 | 1.48749 | element 13 |
| 23 | -75.5934 | 0.1 | air |  |
| 24 | 63.1794 | 6 | 1.48749 | element 14 |
| 25 | -50.5413 | 1.2 | 1.834 | element 15 |
| 26 | -240.6249 | d26 | air |  |
| 27 | -103.5005 | 3.5 | 1.80518 | element 16 |
| 28 | -37.232 | 1.1 | 1.795 | element 17 |
| 29 | 116.4975 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.5 | mm | 0.326 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 55 | mm | 0.22 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.7 | mm | 0.259 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.5 | mm | 0.294 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
