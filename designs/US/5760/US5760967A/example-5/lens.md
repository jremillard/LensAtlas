# Zoom lens, 21 elements, 9.5 to 133 mm, f/1.9 to 2.1

- lens: US5760967A/example-5
- source: US5760967A
- example: Example 5, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 133
- f_number: 1.9 to 2.1
- half_field_deg: 30.05 to 2.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements with spherical
surfaces only. The focal length is 9.5 to 133 mm at f/1.9 to 2.1, with a half field of 30.05 to 2.37
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 9.5 | 1.9 | 30.05 | 0.79 | 48.77 | 3.3 | 8.293521 |
| 2 | 30.04 | not given | not given | 29.95 | 14.36 | 8.55 | 8.304153 |
| 3 | 133 | 2.1 | 2.37 | 47.39 | 3.54 | 1.93 | 8.366577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 724.84 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 108.23 | 2.84 | air |  |
| 3 | 143.62 | 12.53 | 1.43496 / 95.1 | element 2 |
| 4 | -152.05 | 12.2 | air |  |
| 5 | 87.51 | 10.64 | 1.49845 / 81.6 | element 3 |
| 6 | -229.67 | 0.15 | air |  |
| 7 | 50.93 | 5.75 | 1.69979 / 55.5 | element 4 |
| 8 | 85.79 | d8 | air |  |
| 9 | 370.85 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 19.78 | 3.41 | air |  |
| 11 | -154.42 | 0.8 | 1.80811 / 46.6 | element 6 |
| 12 | 107.19 | 3.56 | air |  |
| 13 | -19.33 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 30.74 | 4.36 | 1.85501 / 23.9 | element 8 |
| 15 | -38.62 | d15 | air |  |
| 16 | -30.99 | 0.9 | 1.77621 / 49.6 | element 9 |
| 17 | 37.64 | 3.35 | 1.81265 / 25.4 | element 10 |
| 18 | -466.74 | d18 | air |  |
| 19 | infinity | 1.85 | air | stop |
| 20 | 41537.97 | 4.59 | 1.72794 / 38 | element 11 |
| 21 | -37.34 | 0.1 | air |  |
| 22 | 61.38 | 6.77 | 1.50014 / 65 | element 12 |
| 23 | -30.45 | 1.4 | 1.88814 / 40.8 | element 13 |
| 24 | -97.37 | 0.1 | air |  |
| 25 | 41.81 | 7.56 | 1.51356 / 51 | element 14 |
| 26 | -38.58 | 1.5 | 1.80811 / 46.6 | element 15 |
| 27 | 92.95 | 15.78 | air |  |
| 28 | 201.91 | 6.6 | 1.48915 / 70.2 | element 16 |
| 29 | -37.26 | 0.15 | air |  |
| 30 | -144.87 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 33.24 | 6.64 | 1.48915 / 70.2 | element 18 |
| 32 | -91.55 | 0.15 | air |  |
| 33 | 112.24 | 6.9 | 1.51314 / 60.5 | element 19 |
| 34 | -32.94 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -67.83 | 0.15 | air |  |
| 36 | 55.78 | 5.37 | 1.48915 / 70.2 | element 21 |
| 37 | -126.67 | 3.4 | air |  |
| 38 | infinity | 55.5 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 30.04 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 133 | mm | 0.532 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent says that the index is at the d line, but all 15 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.43496 is the glass or plastic with 1.43385 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
