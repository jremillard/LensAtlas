# Zoom lens, 20 elements, 7.99 to 138.31 mm, f/1.85 to 2.8

- lens: US8824062B2/example-6
- source: US8824062B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 138.31
- f_number: 1.85 to 2.8
- half_field_deg: 36.63 to 2.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 7.99 to 138.31 mm at f/1.85 to 2.8, with
a half field of 36.63 to 2.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 7.99 | 1.85 | 36.635 | 0.76 | 47.75 | 6.64 |
| 2 | 33.24 | 1.85 | 9.17 | 33.98 | 10.61 | 10.55 |
| 3 | 138.31 | 2.8 | 2.26 | 47.68 | 6.18 | 1.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5831.6275 | 1.85 | 1.805181 / 25.4 | element 1 |
| 2 | 94.5187 | 23.131 | air |  |
| 3 | 129.8679 | 15.121 | 1.433871 / 95.2 | element 2 |
| 4 | -122.0668 | 0.12 | air |  |
| 5 | 36.8256 | 11.187 | 1.569075 / 71.3 | element 3 |
| 6 | 314.7516 | d6 | air |  |
| 7 | 45.3039 | 0.8 | 2.0033 / 28.3 | element 4 |
| 8 | 14.4032 | 4.468 | air |  |
| 9 | -44.9979 | 0.8 | 1.882997 / 40.8 | element 5 |
| 10 | 55.8722 | 1.418 | air |  |
| 11 | -72.5468 | 0.8 | 1.834807 / 42.7 | element 6 |
| 12 | 18.2493 | 4.837 | 1.808095 / 22.8 | element 7 |
| 13 | -45.0629 | 0.12 | air |  |
| 14 | 25.9286 | 5.063 | 1.669979 / 39.3 | element 8 |
| 15 | -26.9911 | 0.12 | air |  |
| 16 | -26.7292 | 0.8 | 1.882997 / 40.8 | element 9 |
| 17 | 78.5731 | d17 | air |  |
| 18 | -25.1001 | 3.389 | 1.846609 / 23.8 | element 10 |
| 19 | -14.8443 | 0.8 | 1.816 / 46.6 | element 11 |
| 20 | -162.8142 | d20 | air |  |
| 21 | infinity | 1.605 | air | stop |
| 22 | -19965.9854 | 4.211 | 1.816 / 46.6 | element 12 |
| 23 | -37.5017 | 0.12 | air |  |
| 24 | 59.6504 | 7.606 | 1.51633 / 64.1 | element 13 |
| 25 | -28.7781 | 1.2 | 1.882997 / 40.8 | element 14 |
| 26 | -99.8495 | 29.036 | air |  |
| 27 | -63.8605 | 3.288 | 1.517417 / 52.4 | element 15 |
| 28 | -32.4332 | 2.703 | air |  |
| 29 | 31.1352 | 5.278 | 1.48749 / 70.2 | element 16 |
| 30 | -683.3121 | 1.2 | 1.8061 / 33.3 | element 17 |
| 31 | 21.8211 | 1.073 | air |  |
| 32 | 22.7054 | 8.575 | 1.496999 / 81.5 | element 18 |
| 33 | -23.9376 | 1.2 | 1.882997 / 40.8 | element 19 |
| 34 | -137.5625 | 0.12 | air |  |
| 35 | 64.1092 | 7.746 | 1.595509 / 39.2 | element 20 |
| 36 | -53.853 | 0 | air |  |
| 37 | infinity | 33 | 1.608589 / 46.4 |  |
| 38 | infinity | 13.2 | 1.516329 / 64.1 |  |
| 39 | infinity | 10.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 33.24 | mm | 0.133 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 138.31 | mm | 0.553 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
