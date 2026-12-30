# Zoom lens, 19 elements, 71.4 to 196 mm, f/2.91

- lens: US8416506B2/example-4
- source: US8416506B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 196
- f_number: 2.91
- half_field_deg: 16.9 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 19 elements with spherical surfaces only. The
focal length is 71.4 to 196 mm at f/2.91, with a half field of 16.9 to 6.05 degrees. The table gives
3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d15 | d20 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.4 | 2.91 | 16.9 | 2 | 2 | 25.91 | 29.722 | 61.103195 |
| 2 | 135 | 2.91 | 8.81 | 8.56 | 24.609 | 14.258 | 12.206 | 61.102262 |
| 3 | 196 | 2.91 | 6.05 | 10 | 32.89 | 3 | 13.743 | 61.101913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1045.9991 | 2 | 1.834 / 37.16 | element 1 |
| 2 | 97.1615 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | -456.3712 | 0.1 | air |  |
| 4 | 101.1567 | 9 | 1.49782 / 82.52 | element 3 |
| 5 | -557.8689 | d5 | air |  |
| 6 | 74.2367 | 2 | 1.804398 / 39.58 | element 4 |
| 7 | 51.0499 | 11 | 1.61772 / 49.78 | element 5 |
| 8 | 486.7171 | d8 | air |  |
| 9 | 1114.6545 | 2 | 1.834807 / 42.72 | element 6 |
| 10 | 36.6691 | 7.8157 | air |  |
| 11 | -80.7935 | 2 | 1.48749 / 70.41 | element 7 |
| 12 | 39.9085 | 5.5 | 1.84666 / 23.78 | element 8 |
| 13 | 431.9436 | 3.9771 | air |  |
| 14 | -53.1722 | 2 | 1.603001 / 65.46 | element 9 |
| 15 | 434.1583 | d15 | air |  |
| 16 | -242.6876 | 4 | 1.795041 / 28.69 | element 10 |
| 17 | -60.519 | 0.1 | air |  |
| 18 | 65.5165 | 8 | 1.603001 / 65.46 | element 11 |
| 19 | -63.3283 | 2 | 1.84666 / 23.78 | element 12 |
| 20 | 290.8761 | d20 | air |  |
| 21 | infinity | 2 | air | stop |
| 22 | 54.2771 | 4 | 1.49782 / 82.52 | element 13 |
| 23 | 155.7161 | 0.1 | air |  |
| 24 | 49.4783 | 3 | 1.49782 / 82.52 | element 14 |
| 25 | 79.4482 | 20 | air |  |
| 26 | -135.1336 | 4 | 1.84666 / 23.78 | element 15 |
| 27 | -38.1621 | 2 | 1.66446 / 35.91 | element 16 |
| 28 | 60.6022 | 5 | air |  |
| 29 | 105.0514 | 5 | 1.49782 / 82.52 | element 17 |
| 30 | -95.4182 | 7.0498 | air |  |
| 31 | 81.3474 | 6 | 1.49782 / 82.52 | element 18 |
| 32 | -92.9849 | 2.741 | air |  |
| 33 | -40.2997 | 2 | 1.85026 / 32.35 | element 19 |
| 34 | -82.0021 | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 61.103 | mm | 0.244 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.103 | mm | 0.244 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 196 | mm | 0.784 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.103 | mm | 0.244 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
