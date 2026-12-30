# Zoom lens, 17 elements, 14.4 to 27.4 mm, f/2.92

- lens: US11448893B2/example-4
- source: US11448893B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 27.4
- f_number: 2.92
- half_field_deg: 70.54 to 35.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 17 elements and 4 aspheric surfaces. The focal
length is 14.4 to 27.4 mm at f/2.92, with a half field of 70.54 to 35.27 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d10 | d17 | d18 | d24 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.92 | 70.544 | 36.783 | 2 | 2.687 | 18.377 | 38.139752 |
| 2 | 17.01 | 2.91 | 70.544 | 25.663 | 5.556 | 4.408 | 14.01 | 40.784898 |
| 3 | 27.4 | 2.92 | 35.272 | 1.7 | 17.491 | 3.164 | 1.7 | 54.435585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 3 | 1.804 / 46.6 | element 1 |
| 2 | 33 | 7.275 | air |  |
| 3 | 41.80774 | 2.8 | 1.6935 / 53.2 | element 2 |
| 4 | 22.41099 | 8.629 | air | asphere |
| 5 | 65.6349 | 1.9 | 1.741 / 52.7 | element 3 |
| 6 | 33.83467 | 13.874 | air | asphere |
| 7 | -79.77665 | 2 | 1.59319 / 67.9 | element 4 |
| 8 | 59.40503 | 4 | air |  |
| 9 | 57.71052 | 6.283 | 1.883 / 40.8 | element 5 |
| 10 | -624.68766 | d10 | air |  |
| 11 | 88.00189 | 1.15 | 1.7725 / 49.6 | element 6 |
| 12 | 28.92756 | 5.218 | 1.48749 / 70.4 | element 7 |
| 13 | -237.39954 | 0.2 | air |  |
| 14 | 62.41514 | 2.57 | 1.59349 / 67 | element 8 |
| 15 | 436.07106 | 7.583 | air |  |
| 16 | -660.09319 | 2.088 | 1.7725 / 49.6 | element 9 |
| 17 | -89.226 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -61.76466 | 1.15 | 1.6779 / 55.4 | element 10 |
| 20 | -91.96957 | 2.5 | air |  |
| 21 | -127.4479 | 1.15 | 1.72916 / 54.7 | element 11 |
| 22 | 82.89939 | 1.024 | air |  |
| 23 | 76.38005 | 2.134 | 1.84666 / 23.8 | element 12 |
| 24 | 284.40987 | d24 | air |  |
| 25 | 32.48939 | 4.642 | 1.55332 / 71.7 | element 13, asphere |
| 26 | -824.47129 | 0.6 | air |  |
| 27 | 32.14197 | 1.15 | 1.816 / 46.6 | element 14 |
| 28 | 18.55 | 9.23 | 1.497 / 81.6 | element 15 |
| 29 | -43.54574 | 0.2 | air |  |
| 30 | -56.26075 | 1.15 | 1.883 / 40.8 | element 16 |
| 31 | 23.24938 | 7.318 | 1.59319 / 67.9 | element 17 |
| 32 | -55.62584 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.8751 | -3.97515E-06 | -3.16906E-09 | 1.82067E-12 |
| 6 | 0.1551 | 5.929E-06 | 1.4382E-09 | 0 |
| 25 | -0.5068 | 2.957E-06 | 0 | 0 |
| 32 | -0.219 | 1.0231E-05 | 8.43261E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.139 | mm | 0.153 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 70.544 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17.01 | mm | 0.068 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.784 | mm | 0.163 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 27.4 | mm | 0.11 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.434 | mm | 0.218 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 50.765). The
  patent means something else, or the number was misread.
