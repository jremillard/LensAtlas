# Zoom lens, 21 elements, 8.5 to 127.5 mm, f/1.7 to 2.1

- lens: US5986820A/example-3
- source: US5986820A
- example: Example 3, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.5 to 127.5
- f_number: 1.7 to 2.1
- half_field_deg: 32.9 to 2.45
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of the inner focus type". It has 21
elements with spherical surfaces only. The focal length is 8.5 to 127.5 mm at f/1.7 to 2.1, with a
half field of 32.9 to 2.45 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 22.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 1.7 | 32.9 | 1.11 | 44.42 | 6.2 | 8.246125 |
| 2 | 17 | not given | not given | 19.56 | 23.18 | 8.99 | 8.247432 |
| 3 | 34 | not given | not given | 31.96 | 9.32 | 10.45 | 8.249246 |
| 4 | 68 | not given | not given | 40.17 | 3.39 | 8.17 | 8.231484 |
| 5 | 127.5 | 2.1 | 2.45 | 44.67 | 6.16 | 0.9 | 8.205932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -243.48 | 2.5 | 1.81265 / 25.4 | element 1 |
| 2 | 150.43 | 3.13 | air |  |
| 3 | 229.76 | 7.86 | 1.43985 / 95 | element 2 |
| 4 | -215.69 | 7.33 | air |  |
| 5 | 165.25 | 10.3 | 1.43985 / 95 | element 3 |
| 6 | -156.97 | 0.15 | air |  |
| 7 | 91.92 | 8.25 | 1.6052 / 65.5 | element 4 |
| 8 | -5448.23 | 0.15 | air |  |
| 9 | 53.54 | 5.38 | 1.77621 / 49.6 | element 5 |
| 10 | 88.04 | d10 | air |  |
| 11 | 51.26 | 0.9 | 1.88814 / 40.8 | element 6 |
| 12 | 16.17 | 4.8 | air |  |
| 13 | -63.8 | 0.8 | 1.82017 / 46.6 | element 7 |
| 14 | 27.55 | 4.03 | air |  |
| 15 | 27.93 | 4.2 | 1.826 / 23.7 | element 8 |
| 16 | -54.11 | 0.75 | air |  |
| 17 | -30.52 | 0.8 | 1.77621 / 49.6 | element 9 |
| 18 | 124.76 | d18 | air |  |
| 19 | -26.78 | 0.9 | 1.77621 / 49.6 | element 10 |
| 20 | 45.15 | 2.47 | 1.85501 / 23.9 | element 11 |
| 21 | -318.46 | d21 | air |  |
| 22 | infinity | 1.1 | air | stop |
| 23 | 177.68 | 3.91 | 1.51977 / 52.4 | element 12 |
| 24 | -42.08 | 0.2 | air |  |
| 25 | 112.64 | 2.72 | 1.51977 / 52.4 | element 13 |
| 26 | -179.3 | 0.2 | air |  |
| 27 | 69.16 | 6.04 | 1.51977 / 52.4 | element 14 |
| 28 | -31.66 | 1.3 | 1.82017 / 46.6 | element 15 |
| 29 | -206.87 | 32 | air |  |
| 30 | 65.05 | 5.69 | 1.48915 / 70.2 | element 16 |
| 31 | -41.4 | 0.2 | air |  |
| 32 | -82.84 | 1.4 | 1.83932 / 37.2 | element 17 |
| 33 | 30.46 | 5.78 | 1.50349 / 56.4 | element 18 |
| 34 | -300.07 | 0.2 | air |  |
| 35 | 63.06 | 6.8 | 1.48915 / 70.2 | element 19 |
| 36 | -25.89 | 1.4 | 1.83932 / 37.2 | element 20 |
| 37 | -57.77 | 0.2 | air |  |
| 38 | 36.55 | 4.53 | 1.51314 / 60.5 | element 21 |
| 39 | -607.99 | 4 | air |  |
| 40 | infinity | 30 | 1.60718 / 38 |  |
| 41 | infinity | 16.2 | 1.51825 / 64.2 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 127.5 | mm | 0.51 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent does not say that the indices are at the e line. But its glasses, for example 1.51825 /
  64.2, have the catalog values of the e line with the Abbe number of the d line.
