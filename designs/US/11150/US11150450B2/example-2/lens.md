# Zoom lens, 17 elements, 19.057 to 269.059 mm, f/3.59 to 6.83

- lens: US11150450B2/example-2
- source: US11150450B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.057 to 269.059
- f_number: 3.59 to 6.83
- half_field_deg: 36.69 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 17 elements and 3 aspheric surfaces. The focal length is 19.057 to 269.059 mm at
f/3.59 to 6.83, with a half field of 36.69 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.057 | 3.587 | 36.692 | 2.158 | 32.521 | 1.576 | 6.386 | 1.943 | 31.822878 |
| 2 | 72.47 | 5.2 | 11.086 | 35.844 | 8.612 | 4.928 | 3.034 | 7.494 | 53.449851 |
| 3 | 269.059 | 6.834 | 3.021 | 73.729 | 1.313 | 5.6 | 2.362 | 1.976 | 87.143204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.998 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 82.224 | 8.852 | 1.48749 / 70.44 | element 2 |
| 3 | -1107.516 | 0.131 | air |  |
| 4 | 71.484 | 6.658 | 1.497 / 81.61 | element 3 |
| 5 | 254.724 | d5 | air |  |
| 6 | 64.68 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 15.804 | 8.544 | air |  |
| 8 | -36.258 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 80.644 | 0.131 | air |  |
| 10 | 33.853 | 5.397 | 1.84666 / 23.78 | element 6 |
| 11 | -44.723 | 2.089 | air |  |
| 12 | -25.481 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | -802.816 | d13 | air |  |
| 14 | 23.331 | 3.459 | 1.58313 / 59.46 | element 8, asphere |
| 15 | 513.593 | 2.341 | air | asphere |
| 16 | infinity | 2.869 | air | stop |
| 17 | 68.825 | 1.182 | 1.84666 / 23.78 | element 9 |
| 18 | 22.104 | 5.658 | 1.497 / 81.61 | element 10 |
| 19 | -28.02 | d19 | air |  |
| 20 | -119.82 | 1.182 | 1.7725 / 49.62 | element 11 |
| 21 | 14.104 | 3.672 | 1.68893 / 31.16 | element 12 |
| 22 | 58.156 | d22 | air | asphere |
| 23 | 233.021 | 2.813 | 1.72342 / 37.99 | element 13 |
| 24 | -36.83 | 0.411 | air |  |
| 25 | 22.636 | 5.107 | 1.48749 / 70.44 | element 14 |
| 26 | -33.43 | 1.313 | 1.84666 / 23.78 | element 15 |
| 27 | -548.732 | d27 | air |  |
| 28 | 262.814 | 2.006 | 1.80518 / 25.46 | element 16 |
| 29 | -55.224 | 1.182 | 1.7725 / 49.62 | element 17 |
| 30 | 30.964 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | 1.6341E-06 | 2.943E-07 | -3.5204E-09 | 3.7147E-11 | -7.148E-14 |
| 15 | 0 | 2.8177E-05 | 2.6988E-07 | -2.2911E-09 | 2.3974E-11 | 0 |
| 22 | 0 | -8.3087E-06 | 1.3547E-08 | -8.2567E-10 | 5.4411E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.057 | mm | 0.0762 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 31.827 | mm | 0.127 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 72.47 | mm | 0.29 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 269.059 | mm | 1.08 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
