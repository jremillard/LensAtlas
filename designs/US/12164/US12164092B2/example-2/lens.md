# Zoom lens, 22 elements, 103 to 388.02 mm, f/4.62 to 5.83

- lens: US12164092B2/example-2
- source: US12164092B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388.02
- f_number: 4.62 to 5.83
- half_field_deg: 11.82 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 22 elements with spherical surfaces only. The
focal length is 103 to 388.02 mm at f/4.62 to 5.83, with a half field of 11.82 to 3.1 degrees. The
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
| 1 | 103 | 4.62 | 11.82 | 1.5 | 46.593 | 15.159 | 4 | 5.383 | 14.372 | 11.484 | 47.901939 |
| 2 | 199.97 | 4.93 | 6.02 | 55.612 | 31.949 | 26.204 | 4.086 | 1.988 | 8.72 | 8.052 | 63.775387 |
| 3 | 388.02 | 5.83 | 3.1 | 81.759 | 1.5 | 30.746 | 20.914 | 1.988 | 1.5 | 1.477 | 86.811599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.0819 | 6.148 | 1.59349 / 67 | element 1 |
| 2 | 365.5294 | 0.1 | air |  |
| 3 | 150.4892 | 2.7 | 1.65412 / 39.68 | element 2 |
| 4 | 74.8985 | 0.184 | air |  |
| 5 | 75.551 | 10.418 | 1.43385 / 95.23 | element 3 |
| 6 | 62240.162 | d6 | air |  |
| 7 | 203.4913 | 2.481 | 1.75575 / 24.71 | element 4 |
| 8 | -283.1835 | 1.4 | 1.801 / 34.92 | element 5 |
| 9 | 143.1063 | 3.532 | air |  |
| 10 | -181.9974 | 1.4 | 1.741 / 52.76 | element 6 |
| 11 | 45.8632 | 3.064 | 1.95 / 29.37 | element 7 |
| 12 | 92.4439 | 2.411 | air |  |
| 13 | 176.394 | 1.4 | 1.755 / 52.33 | element 8 |
| 14 | 113.778 | d14 | air |  |
| 15 | 115.0409 | 4.065 | 1.49782 / 82.57 | element 9 |
| 16 | -112.5159 | 0.1 | air |  |
| 17 | 68.2845 | 5.556 | 1.5168 / 64.13 | element 10 |
| 18 | -108.3363 | 1.4 | 1.90265 / 35.77 | element 11 |
| 19 | 421.1558 | d19 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -41.5981 | 1.4 | 1.94594 / 17.98 | element 12 |
| 22 | -50.566 | 0.1 | air |  |
| 23 | -76.3622 | 1.3 | 1.58144 / 40.75 | element 13 |
| 24 | 30.1854 | 4.41 | 1.74077 / 27.74 | element 14 |
| 25 | 1070.2033 | d25 | air |  |
| 26 | -224.0073 | 2.866 | 1.95 / 29.37 | element 15 |
| 27 | -48.5843 | 0.1 | air |  |
| 28 | 74.2943 | 5.215 | 1.48749 / 70.32 | element 16 |
| 29 | -32.154 | 1.3 | 1.84666 / 23.88 | element 17 |
| 30 | -425.6638 | 0.1 | air |  |
| 31 | 57.3899 | 1.986 | 1.801 / 34.92 | element 18 |
| 32 | 101.998 | d32 | air |  |
| 33 | 57.3583 | 1.3 | 1.90265 / 35.77 | element 19 |
| 34 | 27.5241 | 3.049 | air |  |
| 35 | -196.2416 | 2.311 | 1.71736 / 29.52 | element 20 |
| 36 | -51.3377 | d36 | air |  |
| 37 | -57.0496 | 1.3 | 1.741 / 52.76 | element 21 |
| 38 | 50.2631 | 0.1 | air |  |
| 39 | 40.9983 | 3.145 | 1.74077 / 27.74 | element 22 |
| 40 | 303.4325 | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.9 | mm | 0.192 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 199.97 | mm | 0.8 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.78 | mm | 0.255 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 388.02 | mm | 1.55 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.81 | mm | 0.347 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
