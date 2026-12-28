# Zoom lens, 17 elements, 34.178 to 51.689 mm, f/2.43 to 2.55

- lens: US11520126B2/example-8
- source: US11520126B2
- example: Numerical Example 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.178 to 51.689
- f_number: 2.43 to 2.55
- half_field_deg: 27.1 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 17 elements with spherical surfaces only. The focal
length is 34.178 to 51.689 mm at f/2.43 to 2.55, with a half field of 27.1 to 18.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 6000 from surface 1.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d12 | d25 | d35 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 34.1777 | 2.43344 | 27.0963 | 2 | 44.7561 | 2 | 16.5 | 1.006184 |
| 2 | 41.9805 | 2.48036 | 22.3263 | 16.1671 | 23.3636 | 7.9383 | 17.787 | 1.012107 |
| 3 | 51.6888 | 2.54896 | 18.4016 | 27.1616 | 2 | 16.8347 | 19.2597 | 1.019063 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.3927 | 3.5 | 1.80518 / 25.5 | element 1 |
| 2 | 71.63 | 3.8401 | air |  |
| 3 | 73.6164 | 18.3529 | 1.8042 / 46.5 | element 2 |
| 4 | 8284.9266 | d4 | air |  |
| 5 | 102.8959 | 2.8 | 1.62041 / 60.3 | element 3 |
| 6 | 49.0951 | 12.2959 | air |  |
| 7 | -339.6406 | 2.2 | 1.497 / 81.6 | element 4 |
| 8 | 40.8917 | 12.0255 | air |  |
| 9 | -168.1452 | 2.2 | 1.497 / 81.6 | element 5 |
| 10 | 128.4197 | 0.2 | air |  |
| 11 | 60.1374 | 9.763 | 1.53172 / 48.8 | element 6 |
| 12 | -254.6451 | d12 | air |  |
| 13 | -415.1044 | 2 | 1.5168 / 64.2 | element 7 |
| 14 | 66.3265 | 19.5454 | air |  |
| 15 | 144.2842 | 4.2262 | 1.738 / 32.3 | element 8 |
| 16 | -209.9808 | 34.8663 | air |  |
| 17 | infinity | 35.0287 | air | stop in the patent, stop |
| 18 | -40.1474 | 2 | 1.5168 / 64.2 | element 9 |
| 19 | -82.4282 | 0.2 | air |  |
| 20 | -2628.3776 | 6.9315 | 1.4586 / 90.2 | element 10 |
| 21 | -47.1517 | 16.6913 | air |  |
| 22 | 689.2207 | 6.2337 | 1.4586 / 90.2 | element 11 |
| 23 | -73.855 | 2.0252 | air |  |
| 24 | -54.4701 | 2.2 | 1.62041 / 60.3 | element 12 |
| 25 | -80.0906 | d25 | air |  |
| 26 | 123.1954 | 5.8604 | 1.4586 / 90.2 | element 13 |
| 27 | -257.4431 | 0.9777 | air |  |
| 28 | -187.8606 | 2.2 | 1.56732 / 42.8 | element 14 |
| 29 | 65.3898 | 3.9935 | air |  |
| 30 | 188.9371 | 6.829 | 1.4586 / 90.2 | element 15 |
| 31 | -110.4581 | 3.8133 | air |  |
| 32 | -56.2538 | 2.2 | 1.57501 / 41.5 | element 16 |
| 33 | -91.8194 | 0.2 | air |  |
| 34 | 116.3077 | 11.5441 | 1.4586 / 90.2 | element 17 |
| 35 | -75.2963 | d35 | air |  |
| 36 | infinity | 91 | 1.5168 / 64.2 |  |
| 37 | infinity | 1 | air |  |
| 38 | infinity | 1 | 1.47401 / 65.4 |  |
| 39 | infinity | 1 | air |  |
| 40 | infinity | 3 | 1.50847 / 61.2 |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.1777 | mm | 0.137 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00796 | mm | 0.0171 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 41.9805 | mm | 0.168 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01398 | mm | 0.021 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 51.6888 | mm | 0.207 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02106 | mm | 0.0258 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.814188), `bf_2` (calculated 0.723451), `bf_3` (calculated
  0.582616): object is at about 6000 mm, not infinity.
