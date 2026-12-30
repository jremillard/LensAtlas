# Zoom lens, 9 elements, 46.3 to 72.8 mm, f/4.14 to 5.57

- lens: US5801887A/table-2
- source: US5801887A
- example: Table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.3 to 72.8
- f_number: 4.14 to 5.57
- half_field_deg: 36.01 to 25.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens system". It has 9 elements
with spherical surfaces only. The focal length is 46.3 to 72.8 mm at f/4.14 to 5.57, with a half
field of 36.01 to 25.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d19 |
|---|---|---|---|---|---|
| 1 | 46.3 | 4.14 | 36.01 | 19.70693 | 15.458221 |
| 2 | 60 | not given | not given | 8.59884 | 24.02996 |
| 3 | 72.8 | 5.57 | 25.4 | 1.9983 | 32.038603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.6731 | 2 | 1.748099 / 52.3 | element 1 |
| 2 | 25.7624 | 12.4 | air |  |
| 3 | 31.9892 | 3.5 | 1.860741 / 23.01 | element 2 |
| 4 | 40.9794 | d4 | air |  |
| 5 | 92.3941 | 4 | 1.61272 / 58.54 | element 3 |
| 6 | -48.2802 | 0.1 | air |  |
| 7 | 34.5105 | 5 | 1.58913 / 61.09 | element 4 |
| 8 | -379.0352 | 1.3 | air |  |
| 9 | -42.9964 | 2 | 1.79504 / 28.56 | element 5 |
| 10 | 98.184 | 1.2 | air |  |
| 11 | -69.3931 | 4 | 1.5168 / 64.1 | element 6 |
| 12 | -29.0307 | 4 | air |  |
| 13 | infinity | 15.8 | air | stop |
| 14 | -566.3384 | 4.3 | 1.5168 / 64.1 | element 7 |
| 15 | -65.4513 | 18.95 | air |  |
| 16 | -20.6498 | 2 | 1.796681 / 45.37 | element 8 |
| 17 | -45.7446 | 0.1 | air |  |
| 18 | 1938.595 | 4.8 | 1.79631 / 40.9 | element 9 |
| 19 | -118.637 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3 | mm | 0.185 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.4582 | mm | 0.0618 | printed | lens table of Table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.02995 | mm | 0.0961 | printed | lens table of Table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.0386 | mm | 0.128 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
