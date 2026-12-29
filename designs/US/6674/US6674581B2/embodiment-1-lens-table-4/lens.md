# Zoom lens, 16 elements, 11.5 to 230 mm, f/1.65 to 3.58

- lens: US6674581B2/embodiment-1-lens-table-4
- source: US6674581B2
- example: Embodiment 1 lens table 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 11.5 to 230
- f_number: 1.65 to 3.58
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 11.5 to 230 mm at f/1.65 to 3.58. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 11.5 | 1.65 | not given | 0.984 | 72.729 | 17.333 | -0.001233 |
| 2 | 230 | 3.58 | not given | 76.308 | 10.593 | 4.145 | 0.002021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.822 | 2.461 | 1.81264 / 25.2 | element 1 |
| 2 | 76.395 | 10.119 | 1.62286 / 60.1 | element 2 |
| 3 | -982.844 | 0.118 | air |  |
| 4 | 74.025 | 6.447 | 1.71615 / 53.7 | element 3 |
| 5 | 196.241 | d5 | air |  |
| 6 | 95.139 | 1.378 | 1.7762 / 49.3 | element 4 |
| 7 | 16.139 | 7.476 | air |  |
| 8 | -70.424 | 1.181 | 1.7762 / 49.3 | element 5 |
| 9 | 70.424 | 0.049 | air |  |
| 10 | 29.317 | 3.829 | 1.81264 / 25.2 | element 6 |
| 11 | 109.826 | d11 | air |  |
| 12 | -36.055 | 1.181 | 1.8081 / 46.3 | element 7 |
| 13 | 65.427 | 2.697 | 1.81264 / 25.2 | element 8 |
| 14 | -348.95 | d14 | air |  |
| 15 | infinity | 2.628 | air | stop |
| 16 | 691.47 | 6.506 | 1.62286 / 60.1 | element 9 |
| 17 | -47.321 | 0.118 | air |  |
| 18 | 171.62 | 4.262 | 1.62286 / 60.1 | element 10 |
| 19 | -171.62 | 0.118 | air |  |
| 20 | 54.09 | 10.66 | 1.48914 / 70.2 | element 11 |
| 21 | -41.45 | 1.575 | 1.81077 / 40.7 | element 12 |
| 22 | 88.043 | 0.118 | air |  |
| 23 | 29.741 | 8.997 | 1.62286 / 60.1 | element 13 |
| 24 | 1148.88 | 0.138 | air |  |
| 25 | 27.519 | 8.347 | 1.48914 / 70.2 | element 14 |
| 26 | -132.735 | 1.378 | 1.81077 / 40.7 | element 15 |
| 27 | 18.577 | 10.241 | air |  |
| 28 | 58.787 | 4.38 | 1.62286 / 60.1 | element 16 |
| 29 | -58.787 | 32.131 | air |  |
| 30 | infinity | 5 | 1.51824 / 63.9 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 230 | mm | 0.92 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.115 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated -0.0012333),
  `bf_2` (calculated 0.00202125). The patent means something else, or the number was misread.
