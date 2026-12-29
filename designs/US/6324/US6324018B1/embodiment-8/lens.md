# Zoom lens, 16 elements, 28.934 to 290.539 mm, f/4.92 to 7.7

- lens: US6324018B1/embodiment-8
- source: US6324018B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.934 to 290.539
- f_number: 4.92 to 7.7
- half_field_deg: 38.25 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.934 to 290.539 mm at f/4.92 to 7.7, with a half field of
38.25 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.934 | 4.915 | 38.25 | 0.901 | 22.456 | 15.382 | 38.354444 |
| 2 | 90.641 | 6.491 | 13.1 | 21.925 | 10.009 | 4.914 | 76.508238 |
| 3 | 290.539 | 7.697 | 4.2 | 37.122 | 1.3 | 0.9 | 135.624649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.855 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 61.389 | 7.601 | 1.48749 / 70.23 | element 2 |
| 3 | -343.177 | 0.1 | air |  |
| 4 | 42.398 | 5.5 | 1.48749 / 70.23 | element 3 |
| 5 | 155.813 | d5 | air |  |
| 6 | 116.199 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 15.765 | 5.2 | air |  |
| 8 | -48.535 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 82.033 | 0.1 | air |  |
| 10 | 32.739 | 4.65 | 1.80518 / 25.42 | element 6 |
| 11 | -27.082 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -327.84 | 2.008 | air |  |
| 13 | -28.723 | 1.2 | 1.804 / 46.57 | element 8 |
| 14 | -130.482 | d14 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 60.65 | 4 | 1.497 / 81.54 | element 9 |
| 17 | -42.679 | 0.12 | air |  |
| 18 | 35.029 | 3.8 | 1.48749 / 70.23 | element 10 |
| 19 | -161.903 | 1.756 | air |  |
| 20 | -46.456 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -194.714 | d21 | air |  |
| 22 | 28.352 | 4.7 | 1.497 / 81.54 | element 12, asphere |
| 23 | 93.251 | 3.275 | air |  |
| 24 | 164.247 | 1.65 | 1.7725 / 49.6 | element 13 |
| 25 | 55.758 | 1 | air |  |
| 26 | 35.584 | 3.7 | 1.51823 / 58.9 | element 14 |
| 27 | 86.289 | 0.15 | air |  |
| 28 | 34.73 | 4.4 | 1.54814 / 45.79 | element 15 |
| 29 | -262.65 | 2.411 | air |  |
| 30 | -49.144 | 1.5 | 1.83481 / 42.72 | element 16, asphere |
| 31 | 161.383 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 6.8864E-06 | 3.3614E-08 | -3.8567E-11 | 2.7544E-13 |
| 30 | 0 | -2.6563E-05 | -5.0446E-08 | 1.5473E-10 | -1.0337E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.934 | mm | 0.116 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.352 | mm | 0.153 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 90.641 | mm | 0.363 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.352 | mm | 0.153 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 290.539 | mm | 1.16 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.352 | mm | 0.153 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 76.5082),
  `bf_3` (calculated 135.625). The patent means something else, or the number was misread.
