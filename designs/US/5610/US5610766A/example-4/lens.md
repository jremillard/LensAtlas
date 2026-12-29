# Zoom lens, 16 elements, 29.21 to 103.871 mm, f/3.55 to 4.55

- lens: US5610766A/example-4
- source: US5610766A
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.21 to 103.871
- f_number: 3.55 to 4.55
- half_field_deg: 38.08 to 11.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zooming lens system". It has 16 elements
with spherical surfaces only. The focal length is 29.21 to 103.871 mm at f/3.55 to 4.55, with a half
field of 38.08 to 11.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.21 | 3.55 | 38.08 | 1 | 16.607 | 10.264 | 1.1 | 36.560476 |
| 2 | 54.222 | 4.05 | 21.32 | 13.184 | 7.757 | 4.346 | 8.013 | 46.975636 |
| 3 | 103.871 | 4.55 | 11.41 | 27.587 | 1.2 | 0.8 | 11.796 | 60.573372 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.8579 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 84.9667 | 5.7238 | 1.48749 / 70.2 | element 2 |
| 3 | -178.5627 | 0.15 | air |  |
| 4 | 49.0432 | 3.5615 | 1.6968 / 55.52 | element 3 |
| 5 | 136.5761 | d5 | air |  |
| 6 | 66.7945 | 1.2 | 1.7725 / 49.66 | element 4 |
| 7 | 17.9224 | 4.8367 | air |  |
| 8 | 271.0697 | 1.2 | 1.804 / 46.57 | element 5 |
| 9 | 23.0817 | 3.0464 | 1.80518 / 25.43 | element 6 |
| 10 | 121.7144 | 2.8045 | air |  |
| 11 | -27.216 | 1.2 | 1.7725 / 49.66 | element 7 |
| 12 | 91.5955 | 0.15 | air |  |
| 13 | 56.3743 | 2.0791 | 1.80518 / 25.43 | element 8 |
| 14 | -106.5854 | d14 | air |  |
| 15 | infinity | 0.8 | air | stop |
| 16 | 129.8285 | 2.2554 | 1.6968 / 55.52 | element 9 |
| 17 | -55.9718 | 0.15 | air |  |
| 18 | 33.027 | 2.9989 | 1.48749 / 70.2 | element 10 |
| 19 | -298.9479 | 2.0526 | air |  |
| 20 | -32.5119 | 1.4 | 1.80518 / 25.43 | element 11 |
| 21 | -151.5213 | d21 | air |  |
| 22 | 50.7501 | 3.5766 | 1.48749 / 70.2 | element 12 |
| 23 | -56.4758 | 0.15 | air |  |
| 24 | 33.9266 | 4.6296 | 1.84666 / 23.78 | element 13 |
| 25 | 23.561 | 2.8464 | air |  |
| 26 | 524.6992 | 2.1416 | 1.618 / 63.38 | element 14 |
| 27 | -87.9086 | d27 | air |  |
| 28 | -525.8731 | 2.9925 | 1.7725 / 49.66 | element 15 |
| 29 | -40.4291 | 5.6345 | air |  |
| 30 | -22.3283 | 1.5 | 1.7859 / 44.18 | element 16 |
| 31 | -39.8536 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.21 | mm | 0.117 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.561 | mm | 0.146 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 54.222 | mm | 0.217 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.976 | mm | 0.188 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 103.871 | mm | 0.415 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.574 | mm | 0.242 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
