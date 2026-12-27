# Zoom lens, 19 elements, 72.08 to 166.07 mm, f/4.6 to 6.1

- lens: US11953662B2/table-9
- source: US11953662B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 72.08 to 166.07
- f_number: 4.6 to 6.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, lens barrel, and image-capturing
device". It has 19 elements with spherical surfaces only. The focal length is 72.08 to 166.07 mm at
f/4.6 to 6.1. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d16 | d22 | d27 | d31 | d35 | d37 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.08 | 4.6 | not given | 3.949 | 22.031 | 18.383 | 3.798 | 30.538 | 39.195 | 1.000891 |
| 2 | 135 | 5.2 | not given | 37.117 | 10.806 | 13.996 | 7.525 | 26.812 | 54.807 | 0.998578 |
| 3 | 291.36 | 5.8 | not given | 73.015 | 1.523 | 7.001 | 6.039 | 28.297 | 71.085 | 1.00345 |
| 4 | 67.98 | 4.6 | not given | 3.949 | 22.031 | 18.383 | 5.027 | 29.309 | 39.195 | -5.46692 |
| 5 | 113.67 | 5.2 | not given | 37.117 | 10.806 | 13.996 | 11.016 | 23.321 | 54.807 | -18.488386 |
| 6 | 166.07 | 6.1 | not given | 73.015 | 1.523 | 7.001 | 18.376 | 15.96 | 71.085 | -55.834236 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.587 | 5.4 | 1.48749 / 70.2 | element 1 |
| 2 | 452.199 | 0.2 | air |  |
| 3 | 93.385 | 1.95 | 1.834 / 37.2 | element 2 |
| 4 | 55.168 | 7.7 | 1.497 / 81.6 | element 3 |
| 5 | 874.413 | d5 | air |  |
| 6 | -358.557 | 0.96 | 1.76385 / 48.5 | element 4 |
| 7 | 29.403 | 0.569 | air |  |
| 8 | 29.784 | 3.2 | 1.72047 / 34.7 | element 5 |
| 9 | 62.507 | 2.704 | air |  |
| 10 | infinity | 2.7 | 1.5927 / 35.3 | element 6 |
| 11 | -54.422 | 1.39 | air |  |
| 12 | -93.7 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | 27.58 | 3 | 1.74 / 28.3 | element 8 |
| 14 | 79.006 | 3.99 | air |  |
| 15 | -30.492 | 1.2 | 1.59282 / 68.6 | element 9 |
| 16 | -124.524 | d16 | air |  |
| 17 | infinity | 1.8 | air | stop |
| 18 | 137.036 | 4.634 | 1.804 / 46.5 | element 10 |
| 19 | -57.504 | 0.2 | air |  |
| 20 | 45.053 | 6.2 | 1.497 / 81.6 | element 11 |
| 21 | -42.997 | 1.2 | 2.001 / 29.1 | element 12 |
| 22 | -1140.563 | d22 | air |  |
| 23 | 61.508 | 1.2 | 2.001 / 29.1 | element 13 |
| 24 | 31.921 | 5.7 | 1.53775 / 74.7 | element 14 |
| 25 | -211.767 | 0.2 | air |  |
| 26 | 55.543 | 3.2 | 1.881 / 40.1 | element 15 |
| 27 | 1762.466 | d27 | air |  |
| 28 | -7660.58 | 2.13 | 1.84666 / 23.8 | element 16 |
| 29 | -56.886 | 1.98 | air |  |
| 30 | -55.474 | 0.8 | 1.7725 / 49.6 | element 17 |
| 31 | 30.574 | d31 | air |  |
| 32 | -28.295 | 1.3 | 1.61272 / 58.7 | element 18 |
| 33 | -43.3 | 0.2 | air |  |
| 34 | 93.405 | 3.4 | 1.48749 / 70.2 | element 19 |
| 35 | -111.183 | d35 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.08 | mm | 0.288 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 41.18 | mm | 0.165 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 56.8 | mm | 0.227 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 291.36 | mm | 1.17 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 73.07 | mm | 0.292 | printed | TABLE-US-00009 or the text next to it |
| f_4 | focal length | position 4 | 67.98 | mm | 0.272 | printed | TABLE-US-00009 or the text next to it |
| bf_4 | paraxial focus from the last surface with power | position 4 | 41.18 | mm | 0.165 | printed | TABLE-US-00009 or the text next to it |
| f_5 | focal length | position 5 | 113.67 | mm | 0.455 | printed | TABLE-US-00009 or the text next to it |
| bf_5 | paraxial focus from the last surface with power | position 5 | 56.8 | mm | 0.227 | printed | TABLE-US-00009 or the text next to it |
| f_6 | focal length | position 6 | 166.07 | mm | 0.664 | printed | TABLE-US-00009 or the text next to it |
| bf_6 | paraxial focus from the last surface with power | position 6 | 73.07 | mm | 0.292 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_4`
  (calculated 35.2281), `bf_5` (calculated 37.8186), `bf_6` (calculated 16.7508). The patent means
  something else, or the number was misread.
