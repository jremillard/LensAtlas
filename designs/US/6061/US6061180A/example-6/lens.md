# Zoom lens, 16 elements, 28.61 to 131.97 mm

- lens: US6061180A/example-6
- source: US6061180A
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.61 to 131.97
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and 2 aspheric
surfaces. The focal length is 28.61 to 131.97 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.61 | not given | not given | 2.5 | 20.5 | 1 | 2 | 9 | 40.530727 |
| 2 | 59.14 | not given | not given | 20 | 10.53 | 1.86 | 5.75 | 5.25 | 49.652863 |
| 3 | 131.97 | not given | not given | 37.5 | 1.98 | 2.96 | 9.51 | 1.49 | 57.105804 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.129 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 69.891 | 9 | 1.6968 / 55.5 | element 2 |
| 3 | -1273.718 | 0.2 | air |  |
| 4 | 51.589 | 6 | 1.713 / 53.8 | element 3 |
| 5 | 116.063 | d5 | air |  |
| 6 | 81.082 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 16.584 | 7.2 | air |  |
| 8 | -66.656 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 83.144 | 0.2 | air |  |
| 10 | 28.566 | 5.5 | 1.84666 / 23.8 | element 6 |
| 11 | -46.46 | 0.6 | air |  |
| 12 | -36.702 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 56.652 | d13 | air |  |
| 14 | 30.396 | 1 | 1.834 / 37.2 | element 8 |
| 15 | 18.492 | 3.8 | 1.58313 / 59.4 | element 9 |
| 16 | -61.692 | d16 | air | asphere |
| 17 | 27.503 | 3.9 | 1.51742 / 52.4 | element 10 |
| 18 | -22.583 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -70.882 | d19 | air |  |
| 20 | -35.318 | 2.6 | 1.84666 / 23.8 | element 12 |
| 21 | -14.816 | 1 | 1.8061 / 41 | element 13 |
| 22 | 77.541 | d22 | air |  |
| 23 | 84.977 | 6.2 | 1.6968 / 55.5 | element 14 |
| 24 | -25.721 | 0.2 | air | asphere |
| 25 | 72.612 | 2.8 | 1.60311 / 60.7 | element 15 |
| 26 | -329.634 | 4.4 | air |  |
| 27 | -20.431 | 2 | 1.84666 / 23.8 | element 16 |
| 28 | -46.594 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -5.80516E-06 | -1.37535E-08 | -1.64741E-10 | 1.51766E-12 |
| 24 | 0 | 4.755E-07 | 6.23518E-09 | -6.87173E-11 | 1.30172E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.61 | mm | 0.114 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 59.14 | mm | 0.237 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 131.97 | mm | 0.528 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
