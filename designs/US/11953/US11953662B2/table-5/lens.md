# Zoom lens, 20 elements, 72.08 to 155.38 mm, f/4.6 to 5.7

- lens: US11953662B2/table-5
- source: US11953662B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 72.08 to 155.38
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens, lens barrel, and image-capturing
device". It has 20 elements with spherical surfaces only. The focal length is 72.08 to 155.38 mm at
f/4.6 to 5.7. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d26 | d30 | d35 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.08 | 4.6 | not given | 4.727 | 25.708 | 3.798 | 24.55 | 38.879 | 0.999352 |
| 2 | 135 | 5.2 | not given | 39.306 | 14.038 | 6.44 | 21.908 | 50.549 | 0.995806 |
| 3 | 291.36 | 5.8 | not given | 72.871 | 2.069 | 6.039 | 22.308 | 62.518 | 1.00558 |
| 4 | 67.02 | 4.6 | not given | 4.727 | 25.708 | 5.058 | 23.29 | 38.879 | -5.330347 |
| 5 | 109.91 | 5.1 | not given | 39.306 | 14.038 | 9.978 | 18.37 | 50.549 | -17.369459 |
| 6 | 155.38 | 5.7 | not given | 72.871 | 2.069 | 18.5 | 9.848 | 62.518 | -48.02868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.196 | 5.4 | 1.48749 / 70.2 | element 1 |
| 2 | 1048.248 | 0.2 | air |  |
| 3 | 98.354 | 1.95 | 1.834 / 37.2 | element 2 |
| 4 | 55.577 | 7.7 | 1.497 / 81.6 | element 3 |
| 5 | 535.33 | d5 | air |  |
| 6 | -132.192 | 0.96 | 1.6779 / 55.3 | element 4 |
| 7 | 26.384 | 2.55 | 1.85025 / 30 | element 5 |
| 8 | 51.942 | 3.2 | air |  |
| 9 | -628.205 | 2.7 | 1.883 / 40.8 | element 6 |
| 10 | -56.093 | 0.2 | air |  |
| 11 | 337.136 | 1.2 | 1.83481 / 42.7 | element 7 |
| 12 | 23.007 | 4.09 | 1.74077 / 27.8 | element 8 |
| 13 | 73.05 | 3.49 | air |  |
| 14 | -28.923 | 1.2 | 1.83481 / 42.7 | element 9 |
| 15 | -98.641 | d15 | air |  |
| 16 | infinity | 1.8 | air | stop |
| 17 | 392.109 | 3 | 1.804 / 46.5 | element 10 |
| 18 | -67.683 | 0.2 | air |  |
| 19 | 43.172 | 6.2 | 1.497 / 81.6 | element 11 |
| 20 | -39.747 | 1.2 | 2.001 / 29.1 | element 12 |
| 21 | -182.641 | 19.472 | air |  |
| 22 | 87.196 | 1.2 | 2.001 / 29.1 | element 13 |
| 23 | 36.585 | 5.7 | 1.497 / 81.6 | element 14 |
| 24 | -77.089 | 0.2 | air |  |
| 25 | 62.514 | 3.2 | 1.91082 / 35.2 | element 15 |
| 26 | -362.076 | d26 | air |  |
| 27 | -2384.919 | 2.13 | 1.84666 / 23.8 | element 16 |
| 28 | -59.225 | 1.98 | air |  |
| 29 | -56.838 | 0.8 | 1.7725 / 49.6 | element 17 |
| 30 | 35.387 | d30 | air |  |
| 31 | -26.929 | 1.3 | 1.497 / 81.6 | element 18 |
| 32 | -51.275 | 0.2 | air |  |
| 33 | 50.776 | 5.9 | 1.57501 / 41.5 | element 19 |
| 34 | -58.271 | 1.2 | 1.90366 / 31.3 | element 20 |
| 35 | -3275.839 | d35 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.08 | mm | 0.288 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.87 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 52.54 | mm | 0.21 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 291.36 | mm | 1.17 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.51 | mm | 0.258 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 67.02 | mm | 0.268 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power | position 4 | 40.87 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 109.91 | mm | 0.44 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power | position 5 | 52.54 | mm | 0.21 | printed | TABLE-US-00005 or the text next to it |
| f_6 | focal length | position 6 | 155.38 | mm | 0.622 | printed | TABLE-US-00005 or the text next to it |
| bf_6 | paraxial focus from the last surface with power | position 6 | 64.51 | mm | 0.258 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_4`
  (calculated 35.0487), `bf_5` (calculated 34.6795), `bf_6` (calculated 15.9893). The patent means
  something else, or the number was misread.
