# Zoom lens, 15 elements, 1 to 14.61 mm, f/1.65 to 2.53

- lens: US6178049B1/example-9
- source: US6178049B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 14.61
- f_number: 1.65 to 2.53
- half_field_deg: 29.5 to 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and 3 aspheric
surfaces. The focal length is 1 to 14.61 mm at f/1.65 to 2.53, with a half field of 29.5 to 2.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.5 | 0.16 | 7.03 | 3.46 | 0.71 | 0.621243 |
| 2 | 6.03 | not given | not given | 5.41 | 1.78 | 2.26 | 1.91 | 0.620954 |
| 3 | 14.61 | 2.53 | 2.2 | 6.89 | 0.3 | 3.03 | 1.14 | 0.616203 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.769 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.439 | 0.99 | 1.603112 / 60.7 | element 2 |
| 3 | -75.427 | 0.04 | air |  |
| 4 | 6.741 | 0.57 | 1.696797 / 55.5 | element 3 |
| 5 | 17.783 | d5 | air |  |
| 6 | 6.595 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.63 | 0.65 | air |  |
| 8 | -4.919 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 7.35 | 0.11 | air |  |
| 10 | 3.412 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -4.519 | 0.06 | air |  |
| 12 | -3.099 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 51.053 | d13 | air |  |
| 14 | infinity | 0.55 | air | stop |
| 15 | -5.958 | 0.14 | 1.772499 / 49.6 | element 8 |
| 16 | 4.45 | 0.42 | 1.84666 / 23.8 | element 9 |
| 17 | 67.055 | 0.34 | air |  |
| 18 | 6.761 | 0.85 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -3.017 | 0.17 | 1.84666 / 23.8 | element 11 |
| 20 | -4.923 | d20 | air |  |
| 21 | 10.622 | 0.53 | 1.51633 / 64.2 | element 12, asphere |
| 22 | -12.034 | 0.03 | air |  |
| 23 | 4.856 | 0.18 | 1.84666 / 23.8 | element 13 |
| 24 | 2.832 | 0.92 | 1.51633 / 64.2 | element 14 |
| 25 | -11.264 | d25 | air |  |
| 26 | -5.117 | 0.35 | 1.51633 / 64.2 | element 15, asphere |
| 27 | -4.79 | 0.71 | air |  |
| 28 | infinity | 0.24 | 1.55 / 60 |  |
| 29 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 30 | infinity | 0.42 | 1.52 / 64 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 1.42924 | -3.77394E-03 | 8.07351E-05 | -4.17413E-05 | 8.03871E-06 |
| 21 | 10.2571 | -1.93447E-03 | -8.46904E-05 | 2.46044E-05 | -3.54895E-06 |
| 26 | 0.207625 | -3.08758E-04 | 1.00476E-04 | 1.13951E-05 | -1.14348E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 6.03 | mm | 0.0241 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 14.61 | mm | 0.0584 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
