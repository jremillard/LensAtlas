# Zoom lens, 17 elements, 29.338 to 103.831 mm, f/3.55 to 4.55

- lens: US5610766A/example-1
- source: US5610766A
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.338 to 103.831
- f_number: 3.55 to 4.55
- half_field_deg: 37.98 to 11.42
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zooming lens system". It has 17 elements
with spherical surfaces only. The focal length is 29.338 to 103.831 mm at f/3.55 to 4.55, with a
half field of 37.98 to 11.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.338 | 3.55 | 37.98 | 1 | 17.492 | 12.469 | 1 | 36.003256 |
| 2 | 54.256 | 4.05 | 21.28 | 14.091 | 8.415 | 4.576 | 7.359 | 46.168476 |
| 3 | 103.831 | 4.55 | 11.42 | 27.587 | 1.164 | 0.711 | 9.602 | 58.837321 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 173.3134 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 76.093 | 5.3653 | 1.6516 / 58.52 | element 2 |
| 3 | -306.47 | 0.15 | air |  |
| 4 | 40.3065 | 3.8694 | 1.48749 / 70.2 | element 3 |
| 5 | 110.5404 | d5 | air |  |
| 6 | 114.8394 | 1.2 | 1.7725 / 49.66 | element 4 |
| 7 | 17.2546 | 4.7241 | air |  |
| 8 | -127.0125 | 1.2 | 1.83481 / 42.72 | element 5 |
| 9 | 35.4075 | 3.2305 | 1.7552 / 27.51 | element 6 |
| 10 | -63.7779 | 1.4523 | air |  |
| 11 | -29.648 | 1.2 | 1.6968 / 55.52 | element 7 |
| 12 | 67.256 | 0.15 | air |  |
| 13 | 38.8302 | 1.6924 | 1.84666 / 23.78 | element 8 |
| 14 | 140.6603 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 72.9856 | 1.7396 | 1.804 / 46.57 | element 9 |
| 17 | -202.8951 | 0.15 | air |  |
| 18 | 53.0123 | 1.584 | 1.7725 / 49.66 | element 10 |
| 19 | 100.5729 | 0.15 | air |  |
| 20 | 41.9891 | 3.4021 | 1.48749 / 70.2 | element 11 |
| 21 | -39.4591 | 0.9567 | 1.84666 / 23.78 | element 12 |
| 22 | 21091.0872 | d22 | air |  |
| 23 | 41.6767 | 2.2847 | 1.7725 / 49.66 | element 13 |
| 24 | 77.8028 | 0.15 | air |  |
| 25 | 28.5724 | 5.3303 | 1.80518 / 25.43 | element 14 |
| 26 | 20.409 | 3.1344 | air |  |
| 27 | 203.5345 | 2.2414 | 1.51633 / 64.15 | element 15 |
| 28 | -72.6527 | d28 | air |  |
| 29 | -333.329 | 2.7755 | 1.7725 / 49.66 | element 16 |
| 30 | -35.8091 | 2.3014 | air |  |
| 31 | -20.7926 | 1.5 | 1.834 / 37.16 | element 17 |
| 32 | -33.6046 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.338 | mm | 0.117 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.003 | mm | 0.144 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 54.256 | mm | 0.217 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.168 | mm | 0.185 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 103.831 | mm | 0.415 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.835 | mm | 0.235 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
