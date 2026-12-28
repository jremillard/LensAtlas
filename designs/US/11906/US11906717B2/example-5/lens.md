# Zoom lens, 18 elements, 102.5 to 389.998 mm, f/4.1 to 5.87

- lens: US11906717B2/example-5
- source: US11906717B2
- example: Example 5, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 102.5 to 389.998
- f_number: 4.1 to 5.87
- half_field_deg: 12.09 to 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, and image capture device and interchangeable lens unit including the zoom lens system". It
has 18 elements with spherical surfaces only. The focal length is 102.5 to 389.998 mm at f/4.1 to
5.87, with a half field of 12.09 to 3.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d20 | d24 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 102.5002 | 4.09951 | 12.0879 | 2 | 41.3982 | 10.9761 | 2.7867 | 26.377 | 57.2266 | 19.921246 |
| 2 | 199.9999 | 5.30329 | 6.1702 | 29.4223 | 17.9428 | 7.0589 | 8.2796 | 36.9782 | 30.722 | 57.704388 |
| 3 | 389.9983 | 5.8721 | 3.1648 | 69.1048 | 3.1963 | 9.5364 | 2 | 59.8054 | 2 | 82.143201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.0076 | 3 | 1.90043 / 37.4 | element 1 |
| 2 | 85.0062 | 8.8159 | 1.497 / 81.6 | element 2 |
| 3 | 647.6724 | 0.2857 | air |  |
| 4 | 86.1038 | 8.5506 | 1.497 / 81.6 | element 3 |
| 5 | 9477.8908 | d5 | air |  |
| 6 | -335.0315 | 1.4286 | 1.48749 / 70.4 | element 4 |
| 7 | 70.205 | 3.7062 | air |  |
| 8 | -197.3982 | 1.4286 | 1.48749 / 70.4 | element 5 |
| 9 | 49.326 | 3.7022 | 1.84666 / 23.8 | element 6 |
| 10 | 78.6041 | d10 | air |  |
| 11 | infinity | 1.4286 | air | stop |
| 12 | 208.4736 | 4.7479 | 1.91082 / 35.2 | element 7 |
| 13 | -92.9987 | 0.2143 | air |  |
| 14 | 56.1475 | 7.001 | 1.437 / 95.1 | element 8 |
| 15 | -56.1475 | 0.9 | 2.001 / 29.1 | element 9 |
| 16 | -1971.7267 | d16 | air |  |
| 17 | -213.2857 | 1.4286 | 1.74077 / 27.8 | element 10 |
| 18 | 200.8601 | 9 | air |  |
| 19 | 185.6155 | 3.8862 | 1.72916 / 54.7 | element 11 |
| 20 | -73.6911 | d20 | air |  |
| 21 | 1658.5461 | 3 | 1.84666 / 23.8 | element 12 |
| 22 | -61.2898 | 0.8 | 1.72916 / 54.7 | element 13 |
| 23 | 134.9363 | 0.8 | 1.87071 / 40.7 | element 14 |
| 24 | 43.9931 | d24 | air |  |
| 25 | 80.3665 | 5 | 1.48749 / 70.4 | element 15 |
| 26 | -38.9489 | 1.1429 | 1.84666 / 23.8 | element 16 |
| 27 | -53.8172 | d27 | air |  |
| 28 | -79.3084 | 3.2959 | 1.85883 / 30 | element 17 |
| 29 | -39.8188 | 1.2 | 1.72916 / 54.7 | element 18 |
| 30 | 224.6487 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5002 | mm | 0.41 | printed | TABLE-US-00022 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.91983 | mm | 0.0797 | printed | TABLE-US-00022 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.0879 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 199.9999 | mm | 0.8 | printed | TABLE-US-00022 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.70275 | mm | 0.231 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 389.9983 | mm | 1.56 | printed | TABLE-US-00022 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.14551 | mm | 0.329 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
