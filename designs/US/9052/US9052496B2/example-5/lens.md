# Zoom lens, 13 elements, 12.247 to 117.558 mm, f/3.9 to 6.2

- lens: US9052496B2/example-5
- source: US9052496B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.247 to 117.558
- f_number: 3.9 to 6.2
- half_field_deg: 42.65 to 5.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 7 aspheric surfaces. The focal length is 12.247 to 117.558 mm at f/3.9
to 6.2, with a half field of 42.65 to 5.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.247 | 3.9 | 42.65 | 0.8 | 23.989 | 5.681 | 1.805 | 3.635 |
| 2 | 34.012 | 5.5 | 17.65 | 17.145 | 11.463 | 2.5 | 4.571 | 15.881 |
| 3 | 117.558 | 6.2 | 5.3 | 41.211 | 1 | 1.3 | 7.524 | 19.876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.276 | 1.4 | 2.0033 / 28.27 | element 1 |
| 2 | 35.701 | 6.7 | 1.497 / 81.61 | element 2 |
| 3 | 179.682 | 0.1 | air |  |
| 4 | 52.522 | 3.865 | 1.59282 / 68.63 | element 3 |
| 5 | 179.421 | d5 | air |  |
| 6 | 155.698 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 13.5 | 5.279 | air |  |
| 8 | -29.049 | 1.1 | 1.76802 / 49.24 | element 5, asphere |
| 9 | 36.852 | 1.835 | air | asphere |
| 10 | 32.273 | 2.5 | 1.92286 / 18.9 | element 6 |
| 11 | 766.965 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 13.941 | 3.267 | 1.497 / 81.54 | element 7, asphere |
| 14 | 215.658 | 0.1 | air | asphere |
| 15 | 19.642 | 5.647 | 1.61293 / 37 | element 8 |
| 16 | -10.819 | 0.8 | 1.91082 / 35.25 | element 9 |
| 17 | -27.827 | 0.1 | air |  |
| 18 | 20.131 | 0.8 | 1.90366 / 31.32 | element 10 |
| 19 | 7.429 | 4.323 | 1.497 / 81.54 | element 11 |
| 20 | -131.704 | d20 | air |  |
| 21 | -68.343 | 1.1 | 1.53071 / 55.69 | element 12, asphere |
| 22 | 10.73 | d22 | air | asphere |
| 23 | 175.465 | 5.184 | 1.4971 / 81.56 | element 13, asphere |
| 24 | -20.641 | 15.363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 3.2975E-05 | -2.4885E-07 | -2.8015E-10 | 9.9466E-12 | 0 |
| 9 | 0 | 3.1839E-05 | -2.4455E-07 | -2.1269E-10 | 1.2027E-11 | 0 |
| 13 | 0 | -1.111E-05 | 1.5011E-07 | 3.302E-09 | 1.2366E-10 | -1.3832E-12 |
| 14 | 0 | 3.1731E-05 | 5.7923E-10 | -3.8555E-09 | 2.7644E-10 | -3.1016E-12 |
| 21 | 0 | -3.975E-05 | -2.2106E-06 | 4.9317E-08 | -6.7258E-10 | 0 |
| 22 | 0 | -6.6102E-05 | -2.404E-06 | 4.7775E-09 | -4.3615E-11 | 0 |
| 23 | 0 | -6.6622E-06 | 5.3253E-08 | -3.0833E-10 | 5.9212E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.247 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.363 | mm | 0.0615 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.65 deg, position 1 | 10.09 | mm | 0.202 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 34.012 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.363 | mm | 0.0615 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 117.558 | mm | 0.47 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.363 | mm | 0.0615 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
