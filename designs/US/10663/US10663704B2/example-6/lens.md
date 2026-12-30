# Zoom lens, 12 elements, 18.57 to 53.65 mm, f/3.86 to 5.71

- lens: US10663704B2/example-6
- source: US10663704B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.57 to 53.65
- f_number: 3.86 to 5.71
- half_field_deg: 38.88 to 14.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging device and method for
manufacturing the zoom lens". It has 12 elements and one aspheric surface. The focal length is 18.57
to 53.65 mm at f/3.86 to 5.71, with a half field of 38.88 to 14.66 degrees. The table gives 3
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
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.57 | 3.86 | 38.88 | 0.2 | 4.00268 | 11.38347 | 17.650112 |
| 2 | 30.16 | 5.01 | 25.76 | 1.76658 | 3.19861 | 4.52189 | 28.154072 |
| 3 | 53.65 | 5.71 | 14.66 | 15.19035 | 4.39731 | 0.19742 | 34.477406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.2988 | 0.8 | 1.846663 / 56.06 | element 1 |
| 2 | 22.93 | 6.9961 | 1.816 / 26.97 | element 2 |
| 3 | 114.2134 | d3 | air |  |
| 4 | 35.9155 | 0.8 | 1.910822 / 36.55 | element 3 |
| 5 | 10.5558 | 7.1298 | air |  |
| 6 | -82.0417 | 0.8 | 1.743197 / 25.39 | element 4 |
| 7 | 20.5024 | 0.2 | air |  |
| 8 | 17.2134 | 3.1607 | 1.92286 / 64.97 | element 5 |
| 9 | -4490.3075 | d9 | air |  |
| 10 | -29.7462 | 0.8 | 1.806099 / 38.96 | element 6 |
| 11 | -109.4759 | d11 | air |  |
| 12 | -377.5996 | 1.0745 | 1.804199 / 27.04 | element 7 |
| 13 | -63.0373 | 0.2 | air |  |
| 14 | 13.6966 | 2.6756 | 1.7725 / 25.19 | element 8 |
| 15 | -24.3635 | 0.8 | 1.846663 / 56.06 | element 9 |
| 16 | 116.0533 | 1.0643 | air |  |
| 17 | infinity | 7.5048 | air | stop |
| 18 | 65996.0514 | 2.4131 | 1.65844 / 24.74 | element 10, asphere |
| 19 | -9.9097 | 0.8 | 1.883 / 31.23 | element 11 |
| 20 | -696.0403 | 5.3367 | air |  |
| 21 | 28.8802 | 2.0264 | 1.680436 / 22.66 | element 12 |
| 22 | 93.8568 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -671200001 | -1.46479E-04 | -5.4484E-07 | -2.43857E-08 | -1.48292E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.57 | mm | 0.0743 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.65 | mm | 0.0706 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.88 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 30.16 | mm | 0.121 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.15 | mm | 0.113 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 53.65 | mm | 0.215 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.48 | mm | 0.138 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
