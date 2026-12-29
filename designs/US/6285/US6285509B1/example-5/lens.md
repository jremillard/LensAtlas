# Zoom lens, 14 elements, 100 to 150.15 mm, f/1 to 3

- lens: US6285509B1/example-5
- source: US6285509B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 150.15
- f_number: 1 to 3
- half_field_deg: 26.55 to 17.75
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and display apparatus having the
same". It has 14 elements with spherical surfaces only. The focal length is 100 to 150.15 mm at f/1
to 3, with a half field of 26.55 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 100 | 1 | 26.55 | 33.97 | 17.54 | 32.31 | 2.93 | 22.297011 |
| 2 | 136.3 | 2.4 | not given | 8.76 | 42.76 | 17.92 | 17.32 | 22.289986 |
| 3 | 150.15 | 3 | 17.75 | 2.81 | 48.71 | 8.33 | 26.91 | 22.288926 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.84 | 17.04 | 1.7432 / 49.3 | element 1 |
| 2 | -3756.301 | 0.28 | air |  |
| 3 | 238.065 | 4.7 | 1.48749 / 70.2 | element 2 |
| 4 | 62.862 | 37.62 | air |  |
| 5 | -100.083 | 4.41 | 1.57099 / 50.8 | element 3 |
| 6 | 172.304 | 1.25 | air |  |
| 7 | 125.526 | 5.88 | 1.84666 / 23.8 | element 4 |
| 8 | 234.088 | d8 | air |  |
| 9 | 379.046 | 7.35 | 1.804 / 46.6 | element 5 |
| 10 | -169.885 | 0.44 | air |  |
| 11 | 135.55 | 9.7 | 1.7432 / 49.3 | element 6 |
| 12 | -91.631 | 3.53 | 1.7552 / 27.5 | element 7 |
| 13 | 403.913 | d13 | air | stop |
| 14 | -142.892 | 3.53 | 1.48749 / 70.2 | element 8 |
| 15 | 107.82 | 2.49 | air |  |
| 16 | 119.454 | 5.29 | 1.84666 / 23.8 | element 9 |
| 17 | 143.772 | d17 | air |  |
| 18 | 546.045 | 15.2 | 1.83481 / 42.7 | element 10 |
| 19 | -103.896 | 5.31 | air |  |
| 20 | -88.135 | 5.29 | 1.76182 / 26.5 | element 11 |
| 21 | 192.346 | 6.57 | air |  |
| 22 | 251.818 | 24.1 | 1.7432 / 49.3 | element 12 |
| 23 | -137.445 | d23 | air |  |
| 24 | 472.968 | 9.4 | 1.7432 / 49.3 | element 13 |
| 25 | -1071.045 | 0.44 | air |  |
| 26 | 191.838 | 9.4 | 1.7432 / 49.3 | element 14 |
| 27 | 472.256 | 10.29 | air |  |
| 28 | infinity | 88.16 | 1.51633 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.32255 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 136.3 | mm | 0.545 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.32255 | mm | 0.0682 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 150.15 | mm | 0.601 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.32255 | mm | 0.0751 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 22.297),
  `bf_2` (calculated 22.29), `bf_3` (calculated 22.2889). The patent means something else, or the
  number was misread.
