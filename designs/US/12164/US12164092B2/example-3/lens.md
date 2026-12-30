# Zoom lens, 22 elements, 103 to 388.04 mm, f/4.62 to 5.83

- lens: US12164092B2/example-3
- source: US12164092B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.04
- f_number: 4.62 to 5.83
- half_field_deg: 11.82 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 22 elements with spherical surfaces only. The
focal length is 103 to 388.04 mm at f/4.62 to 5.83, with a half field of 11.82 to 3.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d19 | d20 | d25 | d32 | d36 | d40 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.62 | 11.82 | 1.5 | 40.113 | 15.131 | 4 | 7.071 | 16.596 | 12.489 | 39.904699 |
| 2 | 200 | 4.93 | 6.02 | 54.472 | 28.747 | 19.545 | 4 | 3.711 | 10.398 | 7.935 | 60.880505 |
| 3 | 388.04 | 5.83 | 3.1 | 81.5 | 1.5 | 28.671 | 17.8 | 1.89 | 1.5 | 1.392 | 82.571521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.7306 | 6.02 | 1.59349 / 67 | element 1 |
| 2 | 328.7987 | 8 | air |  |
| 3 | 134.2907 | 2.7 | 1.65412 / 39.68 | element 2 |
| 4 | 68.5106 | 0.4 | air |  |
| 5 | 68.485 | 10.473 | 1.43385 / 95.23 | element 3 |
| 6 | 2324.1739 | d6 | air |  |
| 7 | 323.8481 | 2.841 | 1.75575 / 24.71 | element 4 |
| 8 | -129.6662 | 1.4 | 1.801 / 34.92 | element 5 |
| 9 | 155.4044 | 3.304 | air |  |
| 10 | -195.861 | 1.4 | 1.741 / 52.76 | element 6 |
| 11 | 45.3342 | 2.982 | 1.95 / 29.37 | element 7 |
| 12 | 89.5106 | 1.864 | air |  |
| 13 | 103.6818 | 1.4 | 1.755 / 52.33 | element 8 |
| 14 | 84.0486 | d14 | air |  |
| 15 | 108.2974 | 4.023 | 1.49782 / 82.57 | element 9 |
| 16 | -112.3609 | 0.1 | air |  |
| 17 | 71.6226 | 5.604 | 1.5168 / 64.13 | element 10 |
| 18 | -96.4853 | 1.4 | 1.90265 / 35.77 | element 11 |
| 19 | 866.0985 | d19 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -48.634 | 1.4 | 1.94594 / 17.98 | element 12 |
| 22 | -61.5868 | 0.1 | air |  |
| 23 | -86.2958 | 1.3 | 1.58144 / 40.75 | element 13 |
| 24 | 30.0588 | 3.766 | 1.74077 / 27.74 | element 14 |
| 25 | 233.802 | d25 | air |  |
| 26 | -1417.5127 | 2.93 | 1.95 / 29.37 | element 15 |
| 27 | -52.0872 | 0.1 | air |  |
| 28 | 75.8091 | 4.852 | 1.48749 / 70.32 | element 16 |
| 29 | -33.5749 | 1.3 | 1.84666 / 23.88 | element 17 |
| 30 | -568.4074 | 0.1 | air |  |
| 31 | 52.7691 | 1.961 | 1.801 / 34.92 | element 18 |
| 32 | 87.4282 | d32 | air |  |
| 33 | 64.2901 | 1.3 | 1.90265 / 35.77 | element 19 |
| 34 | 27.5581 | 3.197 | air |  |
| 35 | -131.848 | 2.204 | 1.71736 / 29.52 | element 20 |
| 36 | -49.6017 | d36 | air |  |
| 37 | -58.2336 | 1.3 | 1.741 / 52.76 | element 21 |
| 38 | 50.5745 | 0.1 | air |  |
| 39 | 41.9718 | 3.372 | 1.74077 / 27.74 | element 22 |
| 40 | 3274.1766 | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.91 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.88 | mm | 0.244 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 388.04 | mm | 1.55 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.57 | mm | 0.33 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
