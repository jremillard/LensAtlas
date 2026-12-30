# Zoom lens, 21 elements, 103 to 388 mm, f/4.79 to 5.83

- lens: US12578563B2/example-6
- source: US12578563B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.79 to 5.83
- half_field_deg: 12 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 21 elements with spherical surfaces only. The
focal length is 103 to 388 mm at f/4.79 to 5.83, with a half field of 12 to 3.05 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d19 | d24 | d31 | d35 | d39 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.79 | 12 | 1.5 | 2.78743 | 43.10977 | 1.5 | 2.78339 | 2.91369 | 11.77968 | 30.82578 |
| 2 | 200 | 4.83 | 6.1 | 51.41466 | 21.86893 | 22.5055 | 7.74332 | 1.5 | 7.2397 | 4.36491 | 33.91392 |
| 3 | 388 | 5.83 | 3.05 | 74.36616 | 38.13088 | 1.5 | 4.48521 | 13.17816 | 2.04512 | 10.41687 | 33.05806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.992 | 7.5 | 1.48749 / 70.32 | element 1 |
| 2 | 2337.2446 | d2 | air |  |
| 3 | 56.6122 | 6.7 | 1.43385 / 95.23 | element 2 |
| 4 | 405.7473 | 0.2 | air |  |
| 5 | 285.7363 | 1.8 | 1.834 / 37.18 | element 3 |
| 6 | 45.4031 | 0.4 | air |  |
| 7 | 45.3768 | 8.1 | 1.43385 / 95.23 | element 4 |
| 8 | -985.401 | d8 | air |  |
| 9 | -121.3238 | 1.3 | 1.49782 / 82.57 | element 5 |
| 10 | 45.246 | 3.913 | air |  |
| 11 | -219.1132 | 1.4 | 1.755 / 52.33 | element 6 |
| 12 | 41.5079 | 5.122 | 2.001 / 29.12 | element 7 |
| 13 | -205.7641 | 2.09 | air |  |
| 14 | -70.1006 | 1.3 | 1.72916 / 54.61 | element 8 |
| 15 | 222.9918 | d15 | air |  |
| 16 | 68.7539 | 4.155 | 1.497 / 81.54 | element 9 |
| 17 | -1376.4126 | 0.2 | air |  |
| 18 | 70.828 | 4.774 | 1.497 / 81.54 | element 10 |
| 19 | -198.7875 | d19 | air |  |
| 20 | 50.2645 | 3.67 | 1.49782 / 82.57 | element 11 |
| 21 | 159.3159 | 2.838 | air |  |
| 22 | -111.4927 | 1.4 | 1.48749 / 70.32 | element 12 |
| 23 | -1001.6428 | 3 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | 118.9159 | 1.3 | 2.00069 / 25.46 | element 13 |
| 26 | 39.7302 | 2.777 | air |  |
| 27 | 59.189 | 6.75 | 1.603 / 65.44 | element 14 |
| 28 | -33.1056 | 1.2 | 1.834 / 37.18 | element 15 |
| 29 | -79.3818 | 1 | air |  |
| 30 | 48.9629 | 3.035 | 1.738 / 32.33 | element 16 |
| 31 | 135.6871 | d31 | air |  |
| 32 | 144.8538 | 3.713 | 1.738 / 32.33 | element 17 |
| 33 | -56.0133 | 1.018 | air |  |
| 34 | -54.2284 | 1.1 | 1.7725 / 49.62 | element 18 |
| 35 | 40.7236 | d35 | air |  |
| 36 | -78.3572 | 2.539 | 1.68893 / 31.16 | element 19 |
| 37 | -49.2437 | 10.535 | air |  |
| 38 | -37.591 | 1.1 | 1.76385 / 48.49 | element 20 |
| 39 | -159.9882 | d39 | air |  |
| 40 | 121.2724 | 4.09 | 1.60342 / 38.03 | element 21 |
| 41 | -528.7246 | 32.801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 32.8 | mm | 0.131 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.8 | mm | 0.131 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.8 | mm | 0.194 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints a full field of 61.00 degrees for position 3. That is a misprint for 6.10
  degrees: 61 degrees is impossible at this focal length, and with 6.10 degrees the image height is
  the same as in the other positions.
