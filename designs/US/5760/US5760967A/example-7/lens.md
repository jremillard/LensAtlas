# Zoom lens, 25 elements, 10 to 440 mm, f/1.75 to 3

- lens: US5760967A/example-7
- source: US5760967A
- example: Example 7, in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 440
- f_number: 1.75 to 3
- half_field_deg: 28.8 to 0.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 25 elements with spherical
surfaces only. The focal length is 10 to 440 mm at f/1.75 to 3, with a half field of 28.8 to 0.71
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 28.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d27 | d46 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.75 | 28.8 | 1.61 | 178.2 | 3.3 | 10.447373 |
| 2 | 69.78 | not given | not given | 91.61 | 69.01 | 22.49 | 10.442312 |
| 3 | 440 | 3 | 0.715 | 120.62 | 2.23 | 60.26 | 10.383717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 351.25 | 5.5 | 1.74618 / 28.3 | element 1 |
| 2 | 176.54 | 0.7 | air |  |
| 3 | 173.22 | 16.1 | 1.43496 / 95.1 | element 2 |
| 4 | 783.98 | 30.06 | air |  |
| 5 | 428.99 | 11.36 | 1.43496 / 95.1 | element 3 |
| 6 | -1169.74 | 0.3 | air |  |
| 7 | 205.95 | 14.38 | 1.43496 / 95.1 | element 4 |
| 8 | 2658.3 | 0.3 | air |  |
| 9 | 138.07 | 14.07 | 1.49845 / 81.6 | element 5 |
| 10 | 386.01 | d10 | air |  |
| 11 | 2124.62 | 2 | 1.82017 / 46.6 | element 6 |
| 12 | 43.15 | 5.13 | air |  |
| 13 | -193.71 | 1.8 | 1.77621 / 49.6 | element 7 |
| 14 | 60.83 | 5.06 | air |  |
| 15 | -70.86 | 1.8 | 1.77621 / 49.6 | element 8 |
| 16 | 48.78 | 6.62 | 1.93306 / 21.3 | element 9 |
| 17 | -304.69 | d17 | air |  |
| 18 | 209.91 | 8.62 | 1.49845 / 81.6 | element 10 |
| 19 | -110.14 | 0.3 | air |  |
| 20 | 169.61 | 2.5 | 1.81265 / 25.4 | element 11 |
| 21 | 80.28 | 11.39 | 1.48915 / 70.2 | element 12 |
| 22 | -148.81 | 0.2 | air |  |
| 23 | 136.18 | 10.25 | 1.62032 / 63.4 | element 13 |
| 24 | -102.91 | 2.5 | 1.85501 / 23.9 | element 14 |
| 25 | -257.73 | 0.2 | air |  |
| 26 | 84.2 | 6.98 | 1.48915 / 70.2 | element 15 |
| 27 | 362.3 | d27 | air |  |
| 28 | infinity | 3.37 | air | stop |
| 29 | -62.09 | 1.8 | 1.79013 / 44.2 | element 16 |
| 30 | 24.88 | 5.75 | 1.81265 / 25.4 | element 17 |
| 31 | 121.72 | 6.2 | air |  |
| 32 | -31.02 | 1.6 | 1.73234 / 54.7 | element 18 |
| 33 | 32.37 | 10.58 | 1.59911 / 39.2 | element 19 |
| 34 | -28.24 | 24 | air |  |
| 35 | -206.06 | 6.89 | 1.48915 / 70.2 | element 20 |
| 36 | -31.47 | 0.2 | air |  |
| 37 | -53.12 | 2.2 | 1.79013 / 44.2 | element 21 |
| 38 | 42.38 | 7.83 | 1.50349 / 56.4 | element 22 |
| 39 | -50.8 | 1.1 | air |  |
| 40 | 113.61 | 7.33 | 1.55099 / 45.8 | element 23 |
| 41 | -29.41 | 2.2 | 1.81265 / 25.4 | element 24 |
| 42 | -140.3 | 0.2 | air |  |
| 43 | 71.53 | 5.33 | 1.51977 / 52.4 | element 25 |
| 44 | -67.54 | 5 | air |  |
| 45 | infinity | 50 | 1.51825 / 64.2 |  |
| 46 | infinity | d46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 69.78 | mm | 0.279 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 440 | mm | 1.76 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the patent says that the index is at the d line, but all 17 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.43496 is the glass or plastic with 1.43385 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
