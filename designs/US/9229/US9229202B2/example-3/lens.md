# Zoom lens, 21 elements, 8.88 to 170.51 mm, f/1.89 to 2.78

- lens: US9229202B2/example-3
- source: US9229202B2
- example: Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.88 to 170.51
- f_number: 1.89 to 2.78
- half_field_deg: 33.27 to 1.825
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 21 elements. The focal length is 8.88 to 170.51 mm at f/1.89 to 2.78,
with a half field of 33.27 to 1.825 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.88 | 1.89 | 33.27 | 7.07 | 0.85 | 54.34 | 3.88 |
| 2 | 52.4 | 1.89 | 5.885 | 5.26 | 41.4 | 7.85 | 9.82 |
| 3 | 170.51 | 2.78 | 1.825 | 0.71 | 51.96 | 6.37 | 0.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -427.4623 | 2.4 | 1.755199 / 27.51 | element 1 |
| 2 | 92.1360 | 11.75 | 1.438750 / 94.93 | element 2 |
| 3 | -295.8081 | 0.15 | air |  |
| 4 | 382.8176 | 4.99 | 1.496999 / 81.54 | element 3 |
| 5 | -382.8176 | d5 | air |  |
| 6 | 93.4472 | 8.08 | 1.729157 / 54.68 | element 4 |
| 7 | infinity | 0.12 | air |  |
| 8 | 67.7042 | 5.33 | 1.804000 / 46.57 | element 5 |
| 9 | 135.1389 | d9 | air |  |
| 10 | 62.5508 | 0.82 | 1.834807 / 42.71 | element 6 |
| 11 | 13.8139 | 5.68 | air |  |
| 12 | -48.5431 | 0.82 | 1.834807 / 42.71 | element 7 |
| 13 | 37.3173 | 1.34 | air |  |
| 14 | 25.8463 | 5.81 | 1.846660 / 23.78 | element 8 |
| 15 | -35.1569 | 0.51 | air |  |
| 16 | -26.6573 | 0.9 | 1.882997 / 40.76 | element 9 |
| 17 | 172.8186 | d17 | air |  |
| 18 | -28.4220 | 0.9 | 1.743198 / 49.34 | element 10 |
| 19 | 45.1100 | 2.85 | 1.846660 / 23.78 | element 11 |
| 20 | infinity | d20 | air |  |
| 21 | infinity | 2.41 | air | stop |
| 22 | 111.0172 | 5.25 | 1.603112 / 60.64 | element 12 |
| 23 | -38.9571 | 0.12 | air |  |
| 24 | 505.0781 | 2.5 | 1.808095 / 22.76 | element 13 |
| 25 | -115.0534 | 0.12 | air |  |
| 26 | 79.8859 | 6.81 | 1.487490 / 70.23 | element 14 |
| 27 | -31.9650 | 1.2 | 1.903658 / 31.32 | element 15 |
| 28 | -299.1855 | 34.24 | air |  |
| 29 | 119.8789 | 5.2 | 1.518229 / 58.90 | element 16 |
| 30 | -46.5487 | 0.23 | air |  |
| 31 | 40.5810 | 7.03 | 1.487490 / 70.23 | element 17 |
| 32 | -40.5810 | 1.3 | 1.834807 / 42.73 | element 18 |
| 33 | 27.3325 | 1.29 | air |  |
| 34 | 30.5064 | 10.01 | 1.516330 / 64.14 | element 19 |
| 35 | -24.3440 | 1.25 | 1.834000 / 37.16 | element 20 |
| 36 | -199.8071 | 0.12 | air |  |
| 37 | 65.5161 | 6.32 | 1.567322 / 42.82 | element 21 |
| 38 | -38.7846 | 0 | air |  |
| 39 | infinity | 33 | 1.608589 / 46.44 | prism, filter or cover glass |
| 40 | infinity | 13.2 | 1.516329 / 64.10 | prism, filter or cover glass |
| 41 | infinity | 10.48 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.88 | mm | 0.0355 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.48 | mm | 0.00818 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 52.4 | mm | 0.21 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.48 | mm | 0.0262 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 170.51 | mm | 0.682 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 10.48 | mm | 0.198 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
