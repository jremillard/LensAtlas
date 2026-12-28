# Zoom lens, 17 elements, 34.187 to 51.702 mm, f/2.44 to 2.55

- lens: US11513325B2/example-8
- source: US11513325B2
- example: Numerical Example 8, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.187 to 51.702
- f_number: 2.44 to 2.55
- half_field_deg: 27.09 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection lens
system and image projection device". It has 17 elements with spherical surfaces only. The focal
length is 34.187 to 51.702 mm at f/2.44 to 2.55, with a half field of 27.09 to 18.4 degrees. The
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
| 1 | 34.1871 | 2.43804 | 27.0946 | 2 | 42.7196 | 2 | 16.5 | 1.005145 |
| 2 | 41.9922 | 2.48215 | 22.3213 | 15.5123 | 22.4145 | 7.5016 | 17.7911 | 1.009504 |
| 3 | 51.7016 | 2.54999 | 18.3988 | 25.9815 | 2 | 16.0149 | 19.2232 | 1.014999 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.8622 | 3.5 | 1.80518 / 25.5 | element 1 |
| 2 | 70.7719 | 6.6502 | air |  |
| 3 | 72.9575 | 18.7513 | 1.713 / 53.9 | element 2 |
| 4 | -3623.5646 | d4 | air |  |
| 5 | 99.4119 | 2.8 | 1.62041 / 60.3 | element 3 |
| 6 | 48.4716 | 12.3523 | air |  |
| 7 | -248.1644 | 2.2 | 1.497 / 81.6 | element 4 |
| 8 | 40.5433 | 11.6212 | air |  |
| 9 | -156.7208 | 2.2 | 1.497 / 81.6 | element 5 |
| 10 | 121.3259 | 0.2 | air |  |
| 11 | 60.4106 | 9.5738 | 1.53172 / 48.8 | element 6 |
| 12 | -211.506 | d12 | air |  |
| 13 | -369.7968 | 2 | 1.5168 / 64.2 | element 7 |
| 14 | 66.7295 | 21.5137 | air |  |
| 15 | 140.005 | 4.4744 | 1.738 / 32.3 | element 8 |
| 16 | -207.4191 | 31.7906 | air |  |
| 17 | infinity | 35.4523 | air | stop in the patent, stop |
| 18 | -40.6028 | 2 | 1.5168 / 64.2 | element 9 |
| 19 | -87.8424 | 0.2 | air |  |
| 20 | 61053.9285 | 6.9103 | 1.4586 / 90.2 | element 10 |
| 21 | -47.3838 | 15.9819 | air |  |
| 22 | 565.1838 | 6.2096 | 1.4586 / 90.2 | element 11 |
| 23 | -75.0247 | 2.0415 | air |  |
| 24 | -54.7359 | 2.2 | 1.62041 / 60.3 | element 12 |
| 25 | -81.2972 | d25 | air |  |
| 26 | 132.4539 | 6.3889 | 1.4586 / 90.2 | element 13 |
| 27 | -162.6264 | 0.8713 | air |  |
| 28 | -137.1744 | 2.2 | 1.56732 / 42.8 | element 14 |
| 29 | 65.2146 | 4.1341 | air |  |
| 30 | 210.0383 | 6.6735 | 1.4586 / 90.2 | element 15 |
| 31 | -107.3233 | 3.7538 | air |  |
| 32 | -55.6928 | 2.2 | 1.57501 / 41.5 | element 16 |
| 33 | -87.3895 | 0.2 | air |  |
| 34 | 108.8093 | 11.7356 | 1.4586 / 90.2 | element 17 |
| 35 | -76.222 | d35 | air |  |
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
| f_1 | focal length | position 1 | 34.1871 | mm | 0.137 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00697 | mm | 0.0171 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 41.9922 | mm | 0.168 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0114 | mm | 0.021 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 51.7016 | mm | 0.207 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01699 | mm | 0.0259 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- **Doubtful values** `bf_1` (calculated 0.813108), `bf_2` (calculated 0.72076), `bf_3` (calculated
  0.578425): object is at about 6000 mm, not infinity.
