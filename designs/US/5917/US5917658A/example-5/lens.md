# Zoom lens, 17 elements, 82 to 194.9 mm, f/2.87

- lens: US5917658A/example-5
- source: US5917658A
- example: Example 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82 to 194.9
- f_number: 2.87
- half_field_deg: 14.96 to 6.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 82 to 194.9 mm at f/2.87, with a half field of 14.96 to
6.18 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 | d22 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.87 | 14.96 | 4.414 | 9.0204 | 43.2449 | 10.5361 | 60.002936 |
| 2 | 129.5 | 2.87 | 9.48 | 30.3891 | 6.4894 | 28.8392 | 1.5 | 60.004296 |
| 3 | 194.9 | 2.87 | 6.18 | 44.7483 | 5.1854 | 7.5425 | 9.733 | 60.006406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.9031 | 4.763 | 1.497 / 81.61 | element 1 |
| 2 | 400.8121 | 0.1 | air |  |
| 3 | 107.212 | 2 | 1.74 / 31.71 | element 2 |
| 4 | 69.5641 | 6.1963 | air |  |
| 5 | 69.6186 | 2.05 | 1.84666 / 23.88 | element 3 |
| 6 | 66.7952 | 11.51 | 1.497 / 81.61 | element 4 |
| 7 | 3637.1632 | 0.1 | air |  |
| 8 | 177.387 | 4.264 | 1.497 / 81.61 | element 5 |
| 9 | 910.6598 | d9 | air |  |
| 10 | 817.9745 | 1.6 | 1.7725 / 49.6 | element 6 |
| 11 | 52.6529 | 5.888 | air |  |
| 12 | -146.0056 | 2 | 1.6583 / 57.33 | element 7 |
| 13 | 49.6098 | 0.436 | air |  |
| 14 | 51.3855 | 6.396 | 1.84666 / 23.78 | element 8 |
| 15 | infinity | d15 | air |  |
| 16 | -62.4737 | 2 | 1.7495 / 35.27 | element 9 |
| 17 | -141.697 | d17 | air |  |
| 18 | 240.9969 | 5.539 | 1.6583 / 57.33 | element 10 |
| 19 | -87.4035 | 0.1 | air |  |
| 20 | 103.975 | 7.27 | 1.497 / 81.61 | element 11 |
| 21 | -70.6483 | 1.85 | 1.8061 / 40.95 | element 12 |
| 22 | 1132.4424 | d22 | air |  |
| 23 | infinity | 0.5 | air | stop |
| 24 | 50.5036 | 6.63 | 1.497 / 81.61 | element 13 |
| 25 | 2063.4959 | 0.1 | air |  |
| 26 | 44.4913 | 3.648 | 1.7865 / 50 | element 14 |
| 27 | 62.365 | 8.056 | air |  |
| 28 | 142.6521 | 4.3 | 1.64769 / 33.8 | element 15 |
| 29 | 30.9916 | 20.138 | air |  |
| 30 | 85.8115 | 2 | 1.801 / 34.97 | element 16 |
| 31 | 41.0796 | 12.999 | air |  |
| 32 | 60.7097 | 5.402 | 1.70154 / 41.24 | element 17 |
| 33 | -329.4878 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 129.5 | mm | 0.78 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 194.9 | mm | 0.78 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 127.698). The
  spaces of this position fit the others: their sum and the image distance are the same.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
