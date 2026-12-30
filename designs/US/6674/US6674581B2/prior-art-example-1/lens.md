# Zoom lens, 21 elements, 8 to 160 mm, f/1.65 to 2.56

- lens: US6674581B2/prior-art-example-1
- source: US6674581B2
- example: Prior Art Example 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8 to 160
- f_number: 1.65 to 2.56
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 21 elements with
spherical surfaces only. The focal length is 8 to 160 mm at f/1.65 to 2.56. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d18 | d21 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 1.65 | not given | 0.944 | 55.218 | 6.514 | -0.000024 |
| 2 | 160 | 2.56 | not given | 54.595 | 7.177 | 0.905 | -0.00838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -167.933 | 2.506 | 1.81264 / 25.2 | element 1 |
| 2 | 205.525 | 5.917 | air |  |
| 3 | infinity | 8.182 | 1.43496 / 94.6 | element 2 |
| 4 | -123.571 | 0.116 | air |  |
| 5 | 284.452 | 7.902 | 1.43496 / 94.6 | element 3 |
| 6 | -212.171 | 7.497 | air |  |
| 7 | 124.045 | 9.502 | 1.57098 / 70.9 | element 4 |
| 8 | -302.956 | 0.116 | air |  |
| 9 | 64.461 | 6.206 | 1.82016 / 46.4 | element 5 |
| 10 | 130.958 | d10 | air |  |
| 11 | 54.496 | 0.771 | 1.83932 / 36.9 | element 6 |
| 12 | 14.181 | 6.852 | air |  |
| 13 | -61.901 | 0.771 | 1.83945 / 42.5 | element 7 |
| 14 | 40.862 | 1.368 | air |  |
| 15 | 25.631 | 4.732 | 1.85501 / 23.7 | element 8 |
| 16 | -49.18 | 0.665 | air |  |
| 17 | -32.185 | 0.771 | 1.7762 / 49.3 | element 9 |
| 18 | 79.6 | d18 | air |  |
| 19 | -27.304 | 0.771 | 1.75843 / 52.1 | element 10 |
| 20 | 41.637 | 2.39 | 1.85501 / 23.7 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 1.706 | air | stop |
| 23 | 213.835 | 4.828 | 1.52033 / 58.7 | element 12 |
| 24 | -34.837 | 0.116 | air |  |
| 25 | 153.522 | 3.267 | 1.59143 / 61 | element 13 |
| 26 | -2088.371 | 0.116 | air |  |
| 27 | 51.765 | 7.016 | 1.52033 / 58.7 | element 14 |
| 28 | -36.176 | 1.205 | 1.8081 / 46.3 | element 15 |
| 29 | -518.539 | 32.938 | air |  |
| 30 | 49.07 | 4.655 | 1.51825 / 63.9 | element 16 |
| 31 | -82.602 | 0.116 | air |  |
| 32 | 34.236 | 6.18 | 1.48914 / 70.2 | element 17 |
| 33 | -41.312 | 1.253 | 1.83945 / 42.5 | element 18 |
| 34 | 21.22 | 3.442 | air |  |
| 35 | 31.261 | 8.163 | 1.51825 / 63.9 | element 19 |
| 36 | -22.118 | 1.205 | 1.83945 / 42.5 | element 20 |
| 37 | -94.916 | 0.116 | air |  |
| 38 | 84.626 | 6.426 | 1.48914 / 70.2 | element 21 |
| 39 | -26.108 | 10.665 | air |  |
| 40 | infinity | 33 | 1.58565 / 46.2 |  |
| 41 | infinity | 13.2 | 1.51825 / 63.9 |  |
| 42 | infinity | d42 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Prior Art Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 40.171 | mm | 0.161 | printed | Table 2 of Prior Art Example 1 in text.md |
| f_2 | focal length | position 2 | 160 | mm | 0.64 | printed | lens table of Prior Art Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Back focus: the printed Bf = 40.171 counts the two plane plates as thickness / index.
- Field: the patent prints a screen size of 11.0, the diameter of the image.
