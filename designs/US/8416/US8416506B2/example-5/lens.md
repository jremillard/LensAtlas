# Zoom lens, 20 elements, 71.4 to 196 mm, f/2.91

- lens: US8416506B2/example-5
- source: US8416506B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.91
- half_field_deg: 16.69 to 6.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 20 elements with spherical surfaces only. The
focal length is 71.4 to 196 mm at f/2.91, with a half field of 16.69 to 6.06 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d22 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.91 | 16.69 | 2.683 | 24.804 | 9.527 | 17.138 | 72.475519 |
| 2 | 135 | 2.91 | 8.79 | 24.724 | 16.117 | 4.934 | 8.376 | 72.476885 |
| 3 | 196 | 2.91 | 6.06 | 32.437 | 2 | 5.838 | 13.875 | 72.478888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 547.8686 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 127.0457 | 9 | 1.49782 / 82.52 | element 2 |
| 3 | -387.4049 | 0.1 | air |  |
| 4 | 101.3137 | 8 | 1.49782 / 82.52 | element 3 |
| 5 | -1800.9098 | 0.1 | air |  |
| 6 | 66.1166 | 8 | 1.49782 / 82.52 | element 4 |
| 7 | 235.5025 | d7 | air |  |
| 8 | 106.3241 | 2 | 1.834 / 37.16 | element 5 |
| 9 | 30.3987 | 12.4957 | air |  |
| 10 | -72.3427 | 2 | 1.48749 / 70.41 | element 6 |
| 11 | 37.6638 | 5.5 | 1.84666 / 23.78 | element 7 |
| 12 | 303.0536 | 4.1346 | air |  |
| 13 | -44.9339 | 2 | 1.603001 / 65.46 | element 8 |
| 14 | -1269.0712 | d14 | air |  |
| 15 | 59.3815 | 4 | 1.717004 / 47.93 | element 9 |
| 16 | 227.8818 | 2 | 1.834807 / 42.72 | element 10 |
| 17 | 63.684 | d17 | air |  |
| 18 | -274.5014 | 4 | 1.79952 / 42.24 | element 11 |
| 19 | -75.2662 | 0.1 | air |  |
| 20 | 74.6839 | 8 | 1.603001 / 65.46 | element 12 |
| 21 | -55.331 | 2 | 1.85026 / 32.35 | element 13 |
| 22 | 4084.7965 | d22 | air |  |
| 23 | infinity | 2 | air | stop |
| 24 | 51.4321 | 5 | 1.49782 / 82.52 | element 14 |
| 25 | 2335.6701 | 20 | air |  |
| 26 | 213.2867 | 4 | 1.84666 / 23.78 | element 15 |
| 27 | -57.2867 | 1.5 | 1.688931 / 31.07 | element 16 |
| 28 | 116.1082 | 2.5 | air |  |
| 29 | -213.4066 | 1.5 | 1.58267 / 46.47 | element 17 |
| 30 | 57.4789 | 5 | air |  |
| 31 | 146.7888 | 4 | 1.518601 / 69.98 | element 18 |
| 32 | -72.6641 | 0.6223 | air |  |
| 33 | 84.7129 | 9 | 1.51742 / 52.31 | element 19 |
| 34 | -32.2458 | 2 | 1.85026 / 32.35 | element 20 |
| 35 | -265.8952 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 72.476 | mm | 0.29 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 72.476 | mm | 0.29 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.476 | mm | 0.29 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
