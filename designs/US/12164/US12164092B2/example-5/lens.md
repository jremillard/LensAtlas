# Zoom lens, 22 elements, 103 to 388 mm, f/4.59 to 5.83

- lens: US12164092B2/example-5
- source: US12164092B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 388
- f_number: 4.59 to 5.83
- half_field_deg: 11.82 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 22 elements with spherical surfaces only. The
focal length is 103 to 388 mm at f/4.59 to 5.83, with a half field of 11.82 to 3.1 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d25 | d32 | d36 | d40 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.59 | 11.82 | 1.5 | 26.202 | 5.5 | 9.179 | 14.731 | 7.36 | 57.552626 |
| 2 | 200 | 5.12 | 6.02 | 50.5 | 14.386 | 17.316 | 4.963 | 11.709 | 4.659 | 67.477858 |
| 3 | 388 | 5.83 | 3.1 | 81.5 | 1.5 | 30.202 | 1.5 | 1.743 | 1.413 | 84.111334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.5995 | 6.062 | 1.59349 / 67 | element 1 |
| 2 | 614.9271 | 0.1 | air |  |
| 3 | 127.5358 | 2.7 | 1.65412 / 39.68 | element 2 |
| 4 | 64.1007 | 2.128 | air |  |
| 5 | 64.0911 | 11.515 | 1.43385 / 95.23 | element 3 |
| 6 | -2299.1104 | d6 | air |  |
| 7 | 558.7848 | 3.286 | 1.75575 / 24.71 | element 4 |
| 8 | -100.1309 | 1.4 | 1.8044 / 39.61 | element 5 |
| 9 | 157.1701 | 3.331 | air |  |
| 10 | -153.6457 | 1.4 | 1.713 / 53.96 | element 6 |
| 11 | 39.9817 | 3.229 | 1.90366 / 31.27 | element 7 |
| 12 | 87.8619 | 3.616 | air |  |
| 13 | -196.606 | 1.4 | 1.49782 / 82.57 | element 8 |
| 14 | 122.6029 | d14 | air |  |
| 15 | 85.8569 | 4.906 | 1.43384 / 95.16 | element 9 |
| 16 | -69.5367 | 0.1 | air |  |
| 17 | 71.187 | 5.093 | 1.5186 / 69.89 | element 10 |
| 18 | -75.5884 | 1.3 | 1.834 / 37.18 | element 11 |
| 19 | -510.2295 | 11.417 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -45.2131 | 1.4 | 1.80518 / 25.45 | element 12 |
| 22 | -121.6262 | 1.55 | air |  |
| 23 | -74.431 | 1.3 | 1.603 / 65.44 | element 13 |
| 24 | 31.5335 | 6.569 | 1.72342 / 38.03 | element 14 |
| 25 | -79.1164 | d25 | air |  |
| 26 | -104.2422 | 2.504 | 1.95375 / 32.32 | element 15 |
| 27 | -49.0857 | 0.1 | air |  |
| 28 | 90.0325 | 5.941 | 1.5186 / 69.89 | element 16 |
| 29 | -30.7008 | 1.3 | 1.85478 / 24.8 | element 17 |
| 30 | -177.1216 | 0.15 | air |  |
| 31 | 52.9732 | 2.238 | 1.801 / 34.92 | element 18 |
| 32 | 111.5019 | d32 | air |  |
| 33 | 62.1432 | 1.3 | 1.883 / 40.69 | element 19 |
| 34 | 27.1976 | 3.783 | air |  |
| 35 | -86.2972 | 2.081 | 1.78472 / 25.64 | element 20 |
| 36 | -47.3129 | d36 | air |  |
| 37 | -49.837 | 1.3 | 1.755 / 52.33 | element 21 |
| 38 | 69.3637 | 0.933 | air |  |
| 39 | 50.8477 | 3.544 | 1.6727 / 32.18 | element 22 |
| 40 | -166.1967 | d40 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.55 | mm | 0.23 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.48 | mm | 0.27 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 388 | mm | 1.55 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.11 | mm | 0.336 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
