# Zoom lens, 20 elements, 25.7 to 340 mm, f/3.5 to 5.8

- lens: US7961402B2/embodiment-1
- source: US7961402B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.7 to 340
- f_number: 3.5 to 5.8
- half_field_deg: 30.3 to 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 20
elements with spherical surfaces only. The focal length is 25.7 to 340 mm at f/3.5 to 5.8, with a
half field of 30.3 to 2.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.7 | 3.5 | 30.3 | 2.1 | 32.218 | 2.239 | 7.676 | 2.795 | 41.163918 |
| 2 | 100 | 4.9 | 8 | 50.788 | 12.069 | 5.569 | 4.345 | 6.716 | 57.392402 |
| 3 | 340 | 5.8 | 2.4 | 83.781 | 2 | 7.834 | 2.081 | 1.68 | 72.500391 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.245 | 2.8 | 1.834 / 37.2 | element 1 |
| 2 | 73.266 | 10.188 | 1.43875 / 95 | element 2 |
| 3 | -395.356 | 0.15 | air |  |
| 4 | 70.272 | 8.5 | 1.58913 / 61.2 | element 3 |
| 5 | 602.678 | d5 | air |  |
| 6 | 36.64 | 1.3 | 1.834 / 37.2 | element 4 |
| 7 | 20.782 | 5.646 | air |  |
| 8 | 213.262 | 1.3 | 1.8061 / 40.9 | element 5 |
| 9 | 16.561 | 6.137 | 1.78472 / 25.7 | element 6 |
| 10 | 65.171 | 5.258 | air |  |
| 11 | -25.036 | 1.1 | 1.7725 / 49.6 | element 7 |
| 12 | 47.441 | 2.787 | 1.80518 / 25.4 | element 8 |
| 13 | -99.062 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 31.169 | 3.348 | 1.62299 / 58.2 | element 9 |
| 16 | -100.241 | 0.1 | air |  |
| 17 | 45.7 | 3.942 | 1.48749 / 70.2 | element 10 |
| 18 | -30.485 | 1.1 | 1.80518 / 25.4 | element 11 |
| 19 | -121.511 | d19 | air |  |
| 20 | -33.827 | 1.2 | 1.7432 / 49.3 | element 12 |
| 21 | 21.75 | 2.522 | 1.80518 / 25.4 | element 13 |
| 22 | 56.053 | d22 | air |  |
| 23 | 145.032 | 4.243 | 1.48749 / 70.2 | element 14 |
| 24 | -23.598 | 0.1 | air |  |
| 25 | 66.781 | 2.977 | 1.618 / 63.4 | element 15 |
| 26 | -87.412 | 0.1 | air |  |
| 27 | 27.342 | 5.486 | 1.497 / 81.6 | element 16 |
| 28 | -25.521 | 1.2 | 1.801 / 35 | element 17 |
| 29 | 138.304 | d29 | air |  |
| 30 | -130.507 | 1.2 | 1.805 / 34.6 | element 18 |
| 31 | 34.173 | 1.606 | air |  |
| 32 | -148.058 | 1.2 | 1.7725 / 49.6 | element 19 |
| 33 | 31.301 | 0.1 | air |  |
| 34 | 28.304 | 3.52 | 1.74077 / 27.8 | element 20 |
| 35 | -71.573 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.7 | mm | 0.103 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.16 | mm | 0.165 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 30.3 deg, position 1 | 14.24 | mm | 0.285 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.39 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 340 | mm | 1.36 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 72.49 | mm | 0.29 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
