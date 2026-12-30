# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.64 to 5.85

- lens: US8807854B2/embodiment-1
- source: US8807854B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.64 to 5.85
- half_field_deg: 39.49 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Camera system, interchangeable lens and method of
manufacturing interchangeable lens". It has 10 elements and 3 aspheric surfaces. The focal length is
10.3 to 29.1 mm at f/3.64 to 5.85, with a half field of 39.49 to 15.35 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d20 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.64 | 39.495 | 23.8068 | 14.7252 |
| 2 | 18.75 | 4.58 | 23.27 | 7.9033 | 24.0734 |
| 3 | 29.1 | 5.85 | 15.345 | 1.0085 | 35.5235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.1496 | 1.8 | 1.77377 / 47.17 | element 1 |
| 2 | 8.2125 | 5.45 | air | asphere |
| 3 | 196.3246 | 0.8 | 1.755 / 52.32 | element 2 |
| 4 | 27.6871 | 1.3 | air |  |
| 5 | 16.4584 | 2.4 | 1.84666 / 23.78 | element 3 |
| 6 | 32.8415 | d6 | air |  |
| 7 | 48.1525 | 0.8 | 1.8081 / 22.76 | element 4 |
| 8 | 29.9255 | 1.9 | 1.6516 / 58.55 | element 5 |
| 9 | -48.2103 | 3.5766 | air |  |
| 10 | 9.6852 | 1.95 | 1.603 / 65.44 | element 6 |
| 11 | 25.9987 | 1 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | -2813.1247 | 0.8 | 1.8208 / 42.71 | element 7 |
| 14 | 16.7458 | 0.6 | air | asphere |
| 15 | infinity | 1.15 | air |  |
| 16 | 20.3251 | 1.75 | 1.497 / 81.54 | element 8 |
| 17 | -90.6835 | 0.8 | 1.834 / 37.16 | element 9 |
| 18 | 17.5678 | 0.45 | air |  |
| 19 | 12.4017 | 2.15 | 1.6691 / 55.42 | element 10 |
| 20 | -71.9576 | d20 | air | asphere |
| 21 | infinity | 1 | 1.5168 / 64.1 |  |
| 22 | infinity | 2.13 | air |  |
| 23 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 24 | infinity | 0.3 | air |  |
| 25 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.387 | 1.9235E-05 | 1.45E-07 | 1.3915E-09 | 1.597E-12 |
| 14 | -0.8636 | -3.4025E-05 | 1.6024E-06 | -2.10621E-07 | 7.1555E-09 |
| 20 | -9.509 | 2.456E-04 | 2.77E-06 | -3.17E-08 | 4.6515E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.01 | mm | 0.08 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.495 deg, position 1 | 7.96 | mm | 0.159 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 29.36 | mm | 0.117 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 40.81 | mm | 0.163 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
