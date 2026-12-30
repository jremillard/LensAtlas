# Zoom lens, 19 elements, 203 to 500.93 mm, f/5.6 to 7.1

- lens: US12742953B2/example-2
- source: US12742953B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 203 to 500.93
- f_number: 5.6 to 7.1
- half_field_deg: 6.08 to 1.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements with spherical surfaces only. The focal length is 203 to 500.93 mm at f/5.6 to 7.1, with
a half field of 6.08 to 1.77 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d26 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 203 | 5.6 | 6.08 | 7.8 | 48.87 | 45.93 | 21.43 | 28.22 | 38.743501 |
| 2 | 500.93 | 6.34 | 2.47 | 93.6 | 31.25 | 45.36 | 7.99 | 24.28 | 74.996056 |
| 3 | not given | 7.1 | 1.77 | 107.8 | 14.64 | 46.42 | 3 | 24.19 | 96.354566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 536.59 | 4.83 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.3 | air |  |
| 3 | 251.106 | 8.46 | 1.497 / 81.5 | element 2 |
| 4 | -1673.79 | 61.51 | air |  |
| 5 | 91.05 | 12.15 | 1.497 / 81.5 | element 3 |
| 6 | -1226.452 | 2.7 | 1.6134 / 44.3 | element 4 |
| 7 | 100.224 | d7 | air |  |
| 8 | 624.33 | 4.93 | 1.84666 / 23.8 | element 5 |
| 9 | -101.074 | 1.6 | 1.58267 / 46.4 | element 6 |
| 10 | -8474.517 | 0.82 | air |  |
| 11 | -225.063 | 1.5 | 1.83481 / 42.7 | element 7 |
| 12 | 107.177 | 5.01 | air |  |
| 13 | -106.688 | 1.5 | 1.83481 / 42.7 | element 8 |
| 14 | -376.854 | d14 | air |  |
| 15 | 49.123 | 10.11 | 1.497 / 81.5 | element 9 |
| 16 | -99.75 | 0.55 | air |  |
| 17 | 167.936 | 1.35 | 1.7725 / 49.6 | element 10 |
| 18 | 29.139 | 7.38 | 1.54072 / 47.2 | element 11 |
| 19 | 362.505 | 0.45 | air |  |
| 20 | 108.905 | 7.67 | 1.51823 / 58.9 | element 12 |
| 21 | -35.539 | 1.3 | 1.7725 / 49.6 | element 13 |
| 22 | -596.731 | 8.02 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 61.937 | 1.3 | 2.00069 / 25.5 | element 14 |
| 25 | 33.846 | 4.68 | 1.6134 / 44.3 | element 15 |
| 26 | -84.841 | d26 | air |  |
| 27 | -88.686 | 1.48 | 1.51742 / 52.4 | element 16 |
| 28 | -70.843 | 0.15 | air |  |
| 29 | 206.943 | 0.9 | 1.59522 / 67.7 | element 17 |
| 30 | 29.471 | d30 | air |  |
| 31 | -44.298 | 1.3 | 1.497 / 81.5 | element 18 |
| 32 | 46.471 | 4.98 | 1.72047 / 34.7 | element 19 |
| 33 | -177.536 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 203 | mm | 0.812 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 500.93 | mm | 2 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.65 | mm | 0.155 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 74.9961). The
  patent means something else, or the number was misread.
- Middle and tele position: the patent prints focal lengths of 500.93 and 699.99 mm and image
  distances of 74.20 and 94.84 mm. The table gives 502.6 and 704.7, 75.00 and 96.36 mm. The first
  group comes out with 330.01 mm instead of the printed 329.62 mm, all other groups agree, so one
  number of surfaces 1 to 7 is a misprint. It was not found.
