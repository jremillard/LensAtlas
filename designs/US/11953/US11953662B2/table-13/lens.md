# Zoom lens, 19 elements, 68.47 to 155.16 mm, f/4.6 to 5.6

- lens: US11953662B2/table-13
- source: US11953662B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 68.47 to 155.16
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, lens barrel, and image-capturing
device". It has 19 elements with spherical surfaces only. The focal length is 68.47 to 155.16 mm at
f/4.6 to 5.6. The table gives 6 positions.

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
| 1 | 68.47 | 4.6 | not given | 2.367 | 29.573 | 18.383 | 3.798 | 22.5 | 39.06 | 1.00398 |
| 2 | 135 | 5.3 | not given | 36.943 | 14.613 | 19.474 | 6.767 | 19.532 | 52.929 | 0.999411 |
| 3 | 291.36 | 5.9 | not given | 71.763 | 1.5 | 23.263 | 6.039 | 20.259 | 62.253 | 0.998361 |
| 4 | 64.15 | 4.6 | not given | 2.367 | 29.573 | 18.383 | 4.969 | 21.329 | 39.06 | -4.741687 |
| 5 | 110.32 | 5.3 | not given | 36.943 | 14.613 | 19.474 | 10.324 | 15.974 | 52.929 | -17.471413 |
| 6 | 155.16 | 5.6 | not given | 71.763 | 1.5 | 23.263 | 19.039 | 7.259 | 62.253 | -47.158393 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.594 | 5.4 | 1.48749 / 70.2 | element 1 |
| 2 | 1153.187 | 0.2 | air |  |
| 3 | 116.48 | 1.95 | 1.8044 / 39.6 | element 2 |
| 4 | 60.171 | 7.7 | 1.497 / 81.6 | element 3 |
| 5 | -1472.922 | d5 | air |  |
| 6 | -198.519 | 0.96 | 1.788 / 47.4 | element 4 |
| 7 | 34.444 | 0.569 | air |  |
| 8 | 34.438 | 3.2 | 1.70154 / 41.2 | element 5 |
| 9 | 188.94 | 5.583 | air |  |
| 10 | infinity | 2.7 | 1.57501 / 41.5 | element 6 |
| 11 | -81.923 | 3.405 | air |  |
| 12 | -112.903 | 1.2 | 1.755 / 52.3 | element 7 |
| 13 | 26.842 | 3 | 1.80518 / 25.4 | element 8 |
| 14 | 74.697 | 2.99 | air |  |
| 15 | -44.619 | 1.2 | 1.618 / 63.4 | element 9 |
| 16 | -210.295 | d16 | air |  |
| 17 | infinity | 1.8 | air | stop |
| 18 | 147.63 | 3.5 | 1.804 / 46.5 | element 10 |
| 19 | -88.237 | 0.2 | air |  |
| 20 | 43.827 | 6.2 | 1.497 / 81.6 | element 11 |
| 21 | -49.668 | 1.2 | 2.001 / 29.1 | element 12 |
| 22 | -434.943 | d22 | air |  |
| 23 | 56.044 | 1.2 | 2.001 / 29.1 | element 13 |
| 24 | 29.26 | 5.7 | 1.53775 / 74.7 | element 14 |
| 25 | -289.914 | 0.2 | air |  |
| 26 | 52.059 | 3.2 | 1.881 / 40.1 | element 15 |
| 27 | 960.95 | d27 | air |  |
| 28 | 467.96 | 2.13 | 1.84666 / 23.8 | element 16 |
| 29 | -68.78 | 1.98 | air |  |
| 30 | -70.216 | 0.8 | 1.7725 / 49.6 | element 17 |
| 31 | 29.2 | d31 | air |  |
| 32 | -24.565 | 1.3 | 1.61272 / 58.7 | element 18 |
| 33 | -51.646 | 0.2 | air |  |
| 34 | 95.92 | 3.4 | 1.48749 / 70.2 | element 19 |
| 35 | -78.071 | d35 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 68.47 | mm | 0.274 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 41.05 | mm | 0.164 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 54.92 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 291.36 | mm | 1.17 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.24 | mm | 0.257 | printed | TABLE-US-00013 or the text next to it |
| f_4 | focal length | position 4 | 64.15 | mm | 0.257 | printed | TABLE-US-00013 or the text next to it |
| bf_4 | paraxial focus from the last surface with power | position 4 | 41.05 | mm | 0.164 | printed | TABLE-US-00013 or the text next to it |
| f_5 | focal length | position 5 | 110.32 | mm | 0.441 | printed | TABLE-US-00013 or the text next to it |
| bf_5 | paraxial focus from the last surface with power | position 5 | 54.92 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| f_6 | focal length | position 6 | 155.16 | mm | 0.621 | printed | TABLE-US-00013 or the text next to it |
| bf_6 | paraxial focus from the last surface with power | position 6 | 64.24 | mm | 0.257 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_4`
  (calculated 35.8183), `bf_5` (calculated 36.9576), `bf_6` (calculated 16.5946). The patent means
  something else, or the number was misread.
