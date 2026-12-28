# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.11 to 5.8

- lens: US7158315B2/table-12
- source: US7158315B2
- example: Table 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.11 to 5.8
- half_field_deg: 11.29 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.11 to 5.8, with a half field of
11.29 to 2.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.11 | 11.295 | 2 | 25.89044 | 54.454948 |
| 2 | 134.9 | 4.34 | 5.885 | 33.03379 | 16.7444 | 59.346006 |
| 3 | 294 | 5.8 | 2.715 | 46.59044 | 2 | 88.755634 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 470.204 | 3.4304 | 1.51633 / 64.14 | element 1 |
| 2 | -470.204 | 14.05307 | air |  |
| 3 | 66.8958 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 45.5528 | 9.0276 | 1.48749 / 70.23 | element 3 |
| 5 | -449.7939 | d5 | air |  |
| 6 | -402.2639 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 87.3056 | 1.8292 | air |  |
| 8 | -109.2528 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 27.2177 | 4.2493 | 1.84666 / 23.78 | element 6 |
| 10 | 238.8473 | 2.0018 | air |  |
| 11 | -54.2941 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 405.9871 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 202.2803 | 3.3407 | 1.733997 / 51.47 | element 8 |
| 15 | -69.7514 | 0.2 | air |  |
| 16 | 49.4756 | 6.2066 | 1.496999 / 81.54 | element 9 |
| 17 | -36.3641 | 1.4 | 1.800999 / 34.97 | element 10 |
| 18 | 417.1479 | 0.2 | air |  |
| 19 | 30.2273 | 4.0221 | 1.603112 / 60.64 | element 11 |
| 20 | 106.7084 | 4.7396 | air |  |
| 21 | 66.4249 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 38.1999 | 4.3369 | 1.48749 / 70.23 | element 13 |
| 23 | -91.4989 | 3 | air |  |
| 24 | 195.2029 | 2.8722 | 1.805181 / 25.42 | element 14 |
| 25 | -40.8879 | 1.2 | 1.804398 / 39.58 | element 15 |
| 26 | 39.1832 | 12.6471 | air |  |
| 27 | 71.7192 | 2.3982 | 1.688931 / 31.07 | element 16 |
| 28 | -76.4137 | 1.3004 | air |  |
| 29 | -21.7636 | 1.2 | 1.772499 / 49.6 | element 17 |
| 30 | -61.3686 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
