# Zoom lens, 11 elements, 28.962 to 135.278 mm, f/4.35 to 7.17

- lens: US6433938B1/embodiment-2
- source: US6433938B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.962 to 135.278
- f_number: 4.35 to 7.17
- half_field_deg: 38.3 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
2 aspheric surfaces. The focal length is 28.962 to 135.278 mm at f/4.35 to 7.17, with a half field
of 38.3 to 8.75 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.962 | 4.349 | 38.3 | 0.969 | 21.519 | 8.877 | 40.790611 |
| 2 | 62.333 | 5.888 | 18.55 | 17.678 | 9.027 | 3.958 | 61.335587 |
| 3 | 135.278 | 7.169 | 8.75 | 40.936 | 1.075 | 1.053 | 76.467921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.674 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 85.414 | 6.8 | 1.48749 / 70.23 | element 2 |
| 3 | -202.153 | 0.25 | air |  |
| 4 | 56.462 | 4.8 | 1.741 / 52.64 | element 3 |
| 5 | 136.342 | d5 | air |  |
| 6 | 137.91 | 1.75 | 1.7725 / 49.6 | element 4 |
| 7 | 17.001 | 5.35 | air |  |
| 8 | -30.223 | 1.7 | 1.72916 / 54.68 | element 5 |
| 9 | 38.674 | 0.35 | air | asphere |
| 10 | 35.083 | 3.25 | 1.84666 / 23.78 | element 6 |
| 11 | -92.849 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 36.018 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -89.051 | 0.25 | air |  |
| 15 | 31.126 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | 530.196 | 1 | air |  |
| 17 | -40.014 | 1.54 | 1.84666 / 23.78 | element 9 |
| 18 | 438.423 | d18 | air |  |
| 19 | 31.221 | 4.2 | 1.56384 / 60.67 | element 10 |
| 20 | -48.822 | 11.5 | air |  |
| 21 | -42.255 | 1.7 | 1.79952 / 42.22 | element 11 |
| 22 | -87.963 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.8425E-06 | 6.947E-09 | 1.0087E-10 | -7.678E-13 |
| 22 | 0 | 2.5343E-05 | 1.0044E-07 | -4.784E-10 | 2.0039E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.962 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.79 | mm | 0.163 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 62.333 | mm | 0.249 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.333 | mm | 0.245 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 135.278 | mm | 0.541 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.463 | mm | 0.306 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A10 of surface 22: the patent prints 2.0039 x 10^12. The minus sign of the exponent is lost.
