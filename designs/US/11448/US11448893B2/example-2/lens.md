# Zoom lens, 18 elements, 14.4 to 27.4 mm, f/2.91 to 2.89

- lens: US11448893B2/example-2
- source: US11448893B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 27.4
- f_number: 2.91 to 2.89
- half_field_deg: 57.5 to 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements and 3 aspheric surfaces. The focal
length is 14.4 to 27.4 mm at f/2.91 to 2.89, with a half field of 57.5 to 37.5 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d18 | d23 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.5 | 35.272 | 2 | 2.406 | 17.76 | 38.136322 |
| 2 | 17.52 | 2.92 | 50.9 | 23.314 | 5.735 | 4.3 | 12.837 | 41.168532 |
| 3 | 27.4 | 2.89 | 37.5 | 2.681 | 14.889 | 2.725 | 1.9 | 54.039155 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.00007 | 3 | 1.804 / 46.6 | element 1 |
| 2 | 32.99999 | 8 | air |  |
| 3 | 43.66262 | 2.8 | 1.6935 / 53.2 | element 2 |
| 4 | 21.77326 | 10 | air | asphere |
| 5 | 66.75791 | 1.9 | 1.741 / 52.7 | element 3 |
| 6 | 35.89476 | 11.677 | air | asphere |
| 7 | -102.20375 | 2 | 1.618 / 63.4 | element 4 |
| 8 | 68.44125 | 3.953 | air |  |
| 9 | 57.59931 | 5.905 | 1.883 / 40.8 | element 5 |
| 10 | -8353.9789 | d10 | air |  |
| 11 | 86.93551 | 1.15 | 1.816 / 46.6 | element 6 |
| 12 | 30.24772 | 4.604 | 1.48749 / 70.4 | element 7 |
| 13 | -635.62903 | 0.2 | air |  |
| 14 | 68.69195 | 2.462 | 1.7725 / 49.6 | element 8 |
| 15 | 721.76917 | 8.778 | air |  |
| 16 | 1048.3708 | 2.41 | 1.59349 / 67 | element 9 |
| 17 | -78.39834 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -96.51685 | 1.15 | 1.59349 / 67 | element 10 |
| 20 | -4313.7488 | 2.5 | air |  |
| 21 | -77.26639 | 1.15 | 1.72916 / 54.7 | element 11 |
| 22 | 97.91601 | 2.373 | 1.80809 / 22.8 | element 12 |
| 23 | -388.14126 | d23 | air |  |
| 24 | 30 | 2.856 | 1.741 / 52.7 | element 13 |
| 25 | 22.73754 | 5.338 | 1.49782 / 82.5 | element 14 |
| 26 | 155.18278 | 0.4 | air |  |
| 27 | 30.41105 | 1.15 | 1.816 / 46.6 | element 15 |
| 28 | 19.08159 | 9.044 | 1.55332 / 71.7 | element 16 |
| 29 | -68.93485 | 0.2 | air |  |
| 30 | -508.10216 | 1.15 | 1.90265 / 35.7 | element 17 |
| 31 | 22.37987 | 6.933 | 1.59319 / 67.9 | element 18 |
| 32 | -96.52428 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.9657 | -3.51269E-07 | -1.01786E-09 | 9.51759E-14 |
| 6 | -1.0391 | 6.73249E-06 | 2.01986E-09 | 0 |
| 32 | -2.6844 | 1.12313E-05 | 1.0575E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.136 | mm | 0.153 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.52 | mm | 0.0701 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.168 | mm | 0.165 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 27.4 | mm | 0.11 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.038 | mm | 0.216 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
