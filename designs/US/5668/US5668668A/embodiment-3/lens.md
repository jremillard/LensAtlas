# Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88

- lens: US5668668A/embodiment-3
- source: US5668668A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 20.5 to 34
- f_number: 2.88
- half_field_deg: 47.675 to 32.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 14
elements and one aspheric surface. The focal length is 20.5 to 34 mm at f/2.88, with a half field of
47.675 to 32.16 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | 2.88 | 47.675 | 18.54847 | 3.49271 | 1.3 | 9.14416 | 39.817864 |
| 2 | 24 | 2.88 | 42.57 | 12.02987 | 3.02353 | 3.89859 | 7.61705 | 42.265381 |
| 3 | 28 | 2.88 | 37.58 | 6.96334 | 6.52852 | 6.19148 | 5.08422 | 45.443719 |
| 4 | 34 | 2.88 | 32.16 | 1 | 11.0959 | 7.83521 | 2 | 51.775622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2787 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.5956 | 12.8205 | air |  |
| 3 | -83.4503 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 43.686 | 3.3554 | air |  |
| 5 | -313.6719 | 2.6689 | 1.75692 / 31.6 | element 3 |
| 6 | -98.062 | 0.2 | air |  |
| 7 | 37.0798 | 3.6299 | 1.75692 / 31.6 | element 4 |
| 8 | 78.4894 | d8 | air |  |
| 9 | 49.4652 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 24.3696 | 9.9505 | 1.5186 / 70 | element 6 |
| 11 | -57.419 | d11 | air |  |
| 12 | 39.569 | 2.8332 | 1.713 / 53.9 | element 7 |
| 13 | 126.0564 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -39.3369 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 25.958 | 3.2949 | 1.80518 / 25.4 | element 9 |
| 17 | 115.5584 | d17 | air |  |
| 18 | 55.1843 | 4.2195 | 1.65844 / 50.8 | element 10 |
| 19 | -54.8544 | 1.5 | air |  |
| 20 | 48.388 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 27.2065 | 2.0504 | air |  |
| 22 | 157.1203 | 2.7578 | 1.79668 / 45.4 | element 12 |
| 23 | -119.4629 | 0.2 | air |  |
| 24 | 319.2649 | 6.1314 | 1.6228 / 57 | element 13 |
| 25 | -19.7617 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -51.3296 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.1617E-06 | 7.6785E-09 | -1.3588E-11 | 2.2624E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text prints "F/2 2.88". It is read as F/2.88 at every position, as in the sister embodiments
  2, 4 and 5: at F/2 the picture at 20.5 mm is blurred.
