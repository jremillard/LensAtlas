# Zoom lens, 14 elements, 12.746 to 734.831 mm, f/3.9 to 7.45

- lens: US10295807B2/example-6
- source: US10295807B2
- example: Example 6, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.746 to 734.831
- f_number: 3.9 to 7.45
- half_field_deg: 20.4 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements with spherical surfaces only. The focal length is 12.746 to 734.831 mm at f/3.9 to 7.45,
with a half field of 20.4 to 0.4 degrees. The table gives 3 positions.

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
| 1 | 12.746 | 3.9 | 20.4 | 8.232 | 197.009 | 4.02 |
| 2 | 80.494 | 3.89 | 3.3 | 95.653 | 89.986 | 23.622 |
| 3 | 734.831 | 7.45 | 0.4 | 129.445 | 3.371 | 76.446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.83295 | 2.52 | 1.5168 / 64.2 | element 1 |
| 2 | 97.03196 | 18.237 | 1.497 / 81.54 | element 2 |
| 3 | -320.11075 | 0.1 | air |  |
| 4 | 120.70708 | 11.938 | 1.497 / 81.54 | element 3 |
| 5 | infinity | 1.669 | air |  |
| 6 | -715.57927 | 4 | 1.72342 / 37.95 | element 4 |
| 7 | 249.37292 | d7 | air |  |
| 8 | 3498.29151 | 1 | 2.00069 / 25.46 | element 5 |
| 9 | 21.68831 | 4.483 | 1.92286 / 20.88 | element 6 |
| 10 | 48.22412 | 4.262 | air |  |
| 11 | -46.03674 | 6.728 | 1.95906 / 17.47 | element 7 |
| 12 | -19.65817 | 1.02 | 1.90366 / 31.31 | element 8 |
| 13 | -454.92022 | d13 | air |  |
| 14 | 89.74452 | 3.425 | 1.618 / 63.33 | element 9 |
| 15 | -106.98162 | 0.1 | air |  |
| 16 | 54.76088 | 1 | 1.90366 / 31.31 | element 10 |
| 17 | 28.5614 | 4.535 | 1.618 / 63.33 | element 11 |
| 18 | 684.86066 | d18 | air |  |
| 19 | infinity | 5.444 | air | stop |
| 20 | -48.94954 | 1.096 | 1.5168 / 64.2 | element 12 |
| 21 | -112.20951 | 32.772 | air |  |
| 22 | 90.78467 | 2.327 | 1.5168 / 64.2 | element 13 |
| 23 | -46.73242 | 1.337 | air |  |
| 24 | 16.21666 | 1.856 | 1.83481 / 42.72 | element 14 |
| 25 | 12.24512 | 20 | air |  |
| 26 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 11.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.746 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 80.494 | mm | 0.322 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 734.831 | mm | 2.94 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
