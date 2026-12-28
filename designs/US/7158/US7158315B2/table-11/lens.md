# Zoom lens, 17 elements, 71.4 to 294 mm, f/4.1 to 5.79

- lens: US7158315B2/table-11
- source: US7158315B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.4 to 294
- f_number: 4.1 to 5.79
- half_field_deg: 11.26 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 71.4 to 294 mm at f/4.1 to 5.79, with a half field of
11.26 to 2.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d30 |
|---|---|---|---|---|---|---|
| 1 | 71.4 | 4.1 | 11.255 | 2 | 29.66797 | 47.576054 |
| 2 | 134.9 | 4.28 | 5.87 | 33.62022 | 18.37991 | 53.664268 |
| 3 | 294 | 5.79 | 2.715 | 46.49954 | 2 | 85.74498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 494.116 | 3.3593 | 1.51633 / 64.14 | element 1 |
| 2 | -494.116 | 16.22141 | air |  |
| 3 | 74.6142 | 2.5 | 1.761821 / 26.52 | element 2 |
| 4 | 50.2492 | 8.517 | 1.48749 / 70.23 | element 3 |
| 5 | -409.6962 | d5 | air |  |
| 6 | -572.2854 | 1.4 | 1.772499 / 49.6 | element 4 |
| 7 | 118.2999 | 1.5934 | air |  |
| 8 | -150.1597 | 1.4 | 1.772499 / 49.6 | element 5 |
| 9 | 28.959 | 4.2332 | 1.84666 / 23.78 | element 6 |
| 10 | 159.4762 | 2.3641 | air |  |
| 11 | -56.2166 | 1.4 | 1.772499 / 49.6 | element 7 |
| 12 | 737.8222 | d12 | air |  |
| 13 | 255.4424 | 3.4925 | 1.733997 / 51.47 | element 8 |
| 14 | -65.2491 | 0.2 | air |  |
| 15 | 55.4617 | 5.8677 | 1.496999 / 81.54 | element 9 |
| 16 | -42.2335 | 1.4 | 1.800999 / 34.97 | element 10 |
| 17 | 391.1593 | 0.2 | air |  |
| 18 | 29.8308 | 4.2307 | 1.603112 / 60.64 | element 11 |
| 19 | 109.3078 | 9.9568 | air |  |
| 20 | infinity | 1 | air | stop |
| 21 | 111.2314 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 34.2913 | 3.8688 | 1.48749 / 70.23 | element 13 |
| 23 | -116.1639 | 3.0066 | air |  |
| 24 | 131.0022 | 2.6204 | 1.805181 / 25.42 | element 14 |
| 25 | -42.8081 | 1.2 | 1.804398 / 39.58 | element 15 |
| 26 | 35.6448 | 6.4837 | air |  |
| 27 | 44.2831 | 3.9886 | 1.688931 / 31.07 | element 16 |
| 28 | -53.8284 | 2.7522 | air |  |
| 29 | -23.7792 | 1.2 | 1.772499 / 49.6 | element 17 |
| 30 | -254.9277 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.4 | mm | 0.286 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 134.9 | mm | 0.54 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 294 | mm | 1.18 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
