# Zoom lens, 14 elements, 12.733 to 734.038 mm, f/3.9 to 7.44

- lens: US10295807B2/example-3
- source: US10295807B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.733 to 734.038
- f_number: 3.9 to 7.44
- half_field_deg: 20.3 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 12.733 to 734.038 mm at f/3.9 to 7.44,
with a half field of 20.3 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 12.733 | 3.9 | 20.3 | 11.744 | 205.339 | 3.015 |
| 2 | 80.407 | 3.89 | 3.3 | 107.77 | 91.057 | 21.271 |
| 3 | 734.038 | 7.44 | 0.4 | 145.586 | 3.146 | 71.366 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.84986 | 2.5 | 1.48749 / 70.24 | element 1 |
| 2 | 97.803 | 17.883 | 1.497 / 81.54 | element 2 |
| 3 | -349.91122 | 0.348 | air |  |
| 4 | 130.09067 | 11.504 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 1.331 | air |  |
| 6 | -994.32955 | 4 | 1.801 / 34.97 | element 4 |
| 7 | 353.45348 | d7 | air |  |
| 8 | 895.64822 | 1 | 2.00069 / 25.46 | element 5 |
| 9 | 42.1717 | 5.113 | air |  |
| 10 | -52.08115 | 6.755 | 1.95906 / 17.47 | element 6 |
| 11 | -20.54709 | 1.02 | 1.91082 / 35.25 | element 7 |
| 12 | -433.61467 | d12 | air |  |
| 13 | 84.79772 | 3.423 | 1.618 / 63.33 | element 8 |
| 14 | -106.15374 | 0.1 | air |  |
| 15 | 50.65722 | 1 | 1.90366 / 31.31 | element 9 |
| 16 | 27.03826 | 4.475 | 1.618 / 63.33 | element 10 |
| 17 | 341.26564 | d17 | air |  |
| 18 | infinity | 9.07 | air | stop |
| 19 | -68.73274 | 1 | 1.90043 / 37.37 | element 11 |
| 20 | 365.91418 | 3.396 | air |  |
| 21 | 21.00186 | 4.721 | 1.70154 / 41.24 | element 12 |
| 22 | 36.23985 | 16.127 | air |  |
| 23 | 53.45602 | 1.402 | 1.90043 / 37.37 | element 13 |
| 24 | 10.19297 | 4.964 | 1.62004 / 36.26 | element 14 |
| 25 | -145.6918 | 20 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 9.697 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.733 | mm | 0.0509 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 80.407 | mm | 0.322 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 734.038 | mm | 2.94 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
