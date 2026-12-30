# Zoom lens, 21 elements, 9.5 to 123.5 mm, f/1.7 to 2.1

- lens: US5760967A/example-1
- source: US5760967A
- example: Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.5 to 123.5
- f_number: 1.7 to 2.1
- half_field_deg: 30.05 to 2.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 21 elements with spherical
surfaces only. The focal length is 9.5 to 123.5 mm at f/1.7 to 2.1, with a half field of 30.05 to
2.55 degrees. The table gives 3 positions.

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
| 1 | 9.5 | 1.7 | 30.05 | 1.14 | 51.42 | 4.5 | 8.276686 |
| 2 | 30.04 | not given | not given | 33.14 | 14.28 | 9.64 | 8.272975 |
| 3 | 123.5 | 2.1 | 2.55 | 51.98 | 3.24 | 1.84 | 8.259229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2416.35 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 132.4 | 2.3 | air |  |
| 3 | 184.73 | 12.65 | 1.43496 / 95.1 | element 2 |
| 4 | -156.08 | 13.84 | air |  |
| 5 | 98.12 | 11.61 | 1.49845 / 81.6 | element 3 |
| 6 | -307.33 | 0.5 | air |  |
| 7 | 61.69 | 6.19 | 1.69979 / 55.5 | element 4 |
| 8 | 129.64 | d8 | air |  |
| 9 | 599.24 | 1 | 1.88814 / 40.8 | element 5 |
| 10 | 24.1 | 3.67 | air |  |
| 11 | -120.24 | 0.8 | 1.82017 / 46.6 | element 6 |
| 12 | 123.78 | 3.51 | air |  |
| 13 | -22.87 | 0.8 | 1.77621 / 49.6 | element 7 |
| 14 | 39.63 | 4.62 | 1.85501 / 23.9 | element 8 |
| 15 | -42.35 | d15 | air |  |
| 16 | -32.8 | 0.9 | 1.82017 / 46.6 | element 9 |
| 17 | 48.63 | 3.32 | 1.85501 / 23.9 | element 10 |
| 18 | -300.67 | d18 | air |  |
| 19 | infinity | 1.91 | air | stop |
| 20 | 12579.43 | 5.1 | 1.70559 / 41.2 | element 11 |
| 21 | -34.16 | 0.1 | air |  |
| 22 | 118.95 | 6.39 | 1.51678 / 54.7 | element 12 |
| 23 | -29.86 | 1.4 | 1.83945 / 42.7 | element 13 |
| 24 | -128.11 | 0.1 | air |  |
| 25 | 52.29 | 8.51 | 1.52032 / 59 | element 14 |
| 26 | -27.92 | 1.5 | 1.82017 / 46.6 | element 15 |
| 27 | 811.08 | 20.04 | air |  |
| 28 | -546.1 | 6.51 | 1.51825 / 64.2 | element 16 |
| 29 | -37.49 | 0.15 | air |  |
| 30 | 191.65 | 1.5 | 1.83932 / 37.2 | element 17 |
| 31 | 31.05 | 6.8 | 1.48915 / 70.2 | element 18 |
| 32 | -246.48 | 0.15 | air |  |
| 33 | 215.34 | 6.68 | 1.51825 / 64.2 | element 19 |
| 34 | -34.23 | 1.4 | 1.83932 / 37.2 | element 20 |
| 35 | -86.47 | 0.15 | air |  |
| 36 | 53.33 | 5.4 | 1.48915 / 70.2 | element 21 |
| 37 | -95.33 | 3.4 | air |  |
| 38 | infinity | 50 | 1.51825 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 30.04 | mm | 0.12 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 123.5 | mm | 0.494 | printed | lens table of Example 1 in text.md |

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
