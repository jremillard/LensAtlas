# Zoom lens, 16 elements, 49.544 to 103.7 mm, f/2.5 to 2.55

- lens: US11520126B2/example-7
- source: US11520126B2
- example: Numerical Example 7, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.544 to 103.7
- f_number: 2.5 to 2.55
- half_field_deg: 19.45 to 9.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 16 elements with spherical surfaces only. The focal
length is 49.544 to 103.7 mm at f/2.5 to 2.55, with a half field of 19.45 to 9.41 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d29 | d33 | d39 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 49.5435 | 2.50441 | 19.4494 | 2 | 42.5357 | 54.1414 | 1.1515 | 16.5 | 1.03768 |
| 2 | 71.7373 | 2.5254 | 13.5236 | 29.4032 | 24.3229 | 35.0676 | 7.9079 | 19.6269 | 1.041269 |
| 3 | 103.7 | 2.55051 | 9.4101 | 53.7528 | 6 | 16.9428 | 18.2924 | 21.3405 | 1.039606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.9246 | 3.6 | 1.738 / 32.3 | element 1 |
| 2 | 81.9887 | 1.0318 | air |  |
| 3 | 81.5876 | 17.8058 | 1.48749 / 70.2 | element 2 |
| 4 | -466.1882 | d4 | air |  |
| 5 | 364.2996 | 3 | 1.4586 / 90.2 | element 3 |
| 6 | 51.3932 | 11.3739 | air |  |
| 7 | 377.6084 | 2.3 | 1.437 / 95.1 | element 4 |
| 8 | 48.0166 | 0.2 | air |  |
| 9 | 47.5261 | 8.2602 | 1.83481 / 42.7 | element 5 |
| 10 | 96.9242 | d10 | air |  |
| 11 | -64.3019 | 2 | 1.5168 / 64.2 | element 6 |
| 12 | 141.4002 | d12 | air |  |
| 13 | infinity | 12.839 | air | stop in the patent, stop |
| 14 | 266.5321 | 5.5971 | 1.437 / 95.1 | element 7 |
| 15 | -83.1436 | 2.5868 | air |  |
| 16 | -46.9683 | 2 | 1.5168 / 64.2 | element 8 |
| 17 | -408.4145 | 16.2155 | air |  |
| 18 | 1895.4862 | 8.6633 | 1.55032 / 75.5 | element 9 |
| 19 | -59.8418 | 0.2 | air |  |
| 20 | 94.6328 | 6.5391 | 1.5927 / 35.4 | element 10 |
| 21 | -441.5606 | 10.7951 | air |  |
| 22 | -128.4692 | 2 | 1.673 / 38.3 | element 11 |
| 23 | 89.3391 | 2.0163 | air |  |
| 24 | 157.9912 | 7.3628 | 1.437 / 95.1 | element 12 |
| 25 | -93.4544 | 3.0419 | air |  |
| 26 | -55.7061 | 2.2 | 1.673 / 38.3 | element 13 |
| 27 | -73.8437 | 29.6244 | air |  |
| 28 | 140.4187 | 10.6901 | 1.437 / 95.1 | element 14 |
| 29 | -104.9952 | d29 | air |  |
| 30 | 71.0923 | 2.2 | 1.738 / 32.3 | element 15 |
| 31 | 51.6185 | 3.5628 | air |  |
| 32 | 79.9902 | 5.9654 | 1.437 / 95.1 | element 16 |
| 33 | 512.7269 | d33 | air |  |
| 34 | infinity | 91 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air |  |
| 36 | infinity | 1 | 1.47401 / 65.4 |  |
| 37 | infinity | 1 | air |  |
| 38 | infinity | 3 | 1.50847 / 61.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.5435 | mm | 0.198 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03529 | mm | 0.0248 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 71.7373 | mm | 0.287 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.03859 | mm | 0.0359 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 103.7 | mm | 0.415 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.03653 | mm | 0.0519 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.44119), `bf_2` (calculated -0.198426), `bf_3` (calculated
  -1.53908): object is at about 4000 mm, not infinity.
