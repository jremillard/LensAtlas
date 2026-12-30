# Zoom lens, 16 elements, 7.6 to 111.49 mm, f/1.52 to 1.77

- lens: US6987622B2/table-6
- source: US6987622B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.6 to 111.49
- f_number: 1.52 to 1.77
- half_field_deg: 27.75 to 2.05
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking system". It has 16
elements with spherical surfaces only. The focal length is 7.6 to 111.49 mm at f/1.52 to 1.77, with
a half field of 27.75 to 2.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 7.6 | 1.52 | 27.75 | 0.39 | 52.91 | 1.55 | 8.002329 |
| 2 | 29.11 | not given | not given | 33.92 | 14.8 | 6.13 | 8.007649 |
| 3 | 111.49 | 1.77 | 2.05 | 49.55 | 3.78 | 1.53 | 7.990716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1169.481 | 2.4 | 1.81265 / 25.4 | element 1 |
| 2 | 98.429 | 10.83 | 1.51825 / 64.2 | element 2 |
| 3 | -265.17 | 0.2 | air |  |
| 4 | 124.037 | 8.29 | 1.60548 / 60.7 | element 3 |
| 5 | -281.395 | 0.2 | air |  |
| 6 | 51.797 | 6.46 | 1.64254 / 60.1 | element 4 |
| 7 | 97.915 | d7 | air |  |
| 8 | 71.045 | 0.9 | 1.82017 / 46.6 | element 5 |
| 9 | 17.601 | 6.01 | air |  |
| 10 | -21.542 | 0.9 | 1.77621 / 49.6 | element 6 |
| 11 | 18.397 | 4.63 | 1.85501 / 23.9 | element 7 |
| 12 | -4295.134 | d12 | air |  |
| 13 | -27.245 | 0.9 | 1.79013 / 44.2 | element 8 |
| 14 | 31.613 | 3.84 | 1.85501 / 23.9 | element 9 |
| 15 | 1125.345 | d15 | air |  |
| 16 | infinity | 1.6 | air | stop |
| 17 | infinity | 4.73 | 1.62286 / 60.3 | element 10 |
| 18 | -30.301 | 0.2 | air |  |
| 19 | -314.637 | 6.99 | 1.52033 / 58.9 | element 11 |
| 20 | -19.154 | 1.2 | 1.83945 / 42.7 | element 12 |
| 21 | -62.33 | 0.2 | air |  |
| 22 | 47.509 | 5.72 | 1.51976 / 52.4 | element 13 |
| 23 | -83.974 | 22 | air |  |
| 24 | 95.84 | 1.2 | 1.85504 / 23.8 | element 14 |
| 25 | 32.514 | 2.01 | air |  |
| 26 | 78.907 | 4.8 | 1.48915 / 70.2 | element 15 |
| 27 | -46.367 | 0.2 | air |  |
| 28 | 28.293 | 5.65 | 1.48915 / 70.2 | element 16 |
| 29 | -133.007 | 3.8 | air |  |
| 30 | infinity | 29 | 1.60718 / 38 |  |
| 31 | infinity | 11.2 | 1.51825 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.6 | mm | 0.051 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 29.11 | mm | 0.116 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 111.49 | mm | 0.446 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
