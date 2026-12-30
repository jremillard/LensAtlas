# Zoom lens, 18 elements, 4.43 to 60.25 mm, f/1.63

- lens: US6985303B2/table-1
- source: US6985303B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 60.25
- f_number: 1.63
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 18 elements with
spherical surfaces only. The focal length is 4.43 to 60.25 mm at f/1.63, with a half field of 35.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.63 | 35.8 | 1 | 50.4 | 2.57 | 8.25837 |
| 2 | 17.72 | 1.63 | not given | 21.57 | 22.56 | 9.84 | 8.268908 |
| 3 | 60.25 | 1.63 | not given | 30.15 | 3.23 | 20.59 | 8.277722 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.72 | 1.22 | 1.84665 / 23.8 | element 1 |
| 2 | 48.01 | 5.74 | air |  |
| 3 | 127.13 | 6.1 | 1.72916 / 54.7 | element 2 |
| 4 | -110.25 | 0.1 | air |  |
| 5 | 40.92 | 7.62 | 1.755 / 52.3 | element 3 |
| 6 | -510.03 | d6 | air |  |
| 7 | 73.64 | 0.8 | 1.83481 / 42.7 | element 4 |
| 8 | 15.19 | 2.78 | air |  |
| 9 | -327.65 | 0.8 | 1.834 / 37.2 | element 5 |
| 10 | 46.55 | 2.89 | air |  |
| 11 | -15.28 | 0.8 | 1.7859 / 44.2 | element 6 |
| 12 | 21.88 | 4.32 | 1.80517 / 25.4 | element 7 |
| 13 | -33.32 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -289.59 | 2.53 | 1.64417 / 40.8 | element 8 |
| 16 | -28.69 | 0.1 | air |  |
| 17 | 35.36 | 4.78 | 1.58804 / 66.4 | element 9 |
| 18 | -18.63 | 0.8 | 1.84665 / 23.8 | element 10 |
| 19 | -36.89 | d19 | air |  |
| 20 | -22.23 | 0.8 | 1.7725 / 49.6 | element 11 |
| 21 | 10 | 3.93 | 1.84665 / 23.8 | element 12 |
| 22 | 40.98 | 11.05 | air |  |
| 23 | -25.79 | 0.8 | 1.845 / 43.5 | element 13 |
| 24 | 22.75 | 5.35 | 1.51499 / 54.4 | element 14 |
| 25 | -19.8 | 1 | air |  |
| 26 | 29.6 | 4.88 | 1.497 / 81.6 | element 15 |
| 27 | -28.56 | 0.5 | air |  |
| 28 | -921.11 | 1 | 1.8061 / 33.3 | element 16 |
| 29 | 19.66 | 5.36 | 1.497 / 81.6 | element 17 |
| 30 | -28.94 | 0.1 | air |  |
| 31 | 37 | 2.86 | 1.73253 / 54.7 | element 18 |
| 32 | -265.48 | 0 | air |  |
| 33 | infinity | 21 | 1.70154 / 41.1 |  |
| 34 | infinity | 6.75 | 1.51633 / 64.1 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 17.72 | mm | 0.0709 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 60.25 | mm | 0.241 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.033 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
